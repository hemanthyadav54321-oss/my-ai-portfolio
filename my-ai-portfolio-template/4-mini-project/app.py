import json
import os
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import APIError, Groq


load_dotenv()

st.set_page_config(page_title="Product Listing Studio", page_icon="🛍️", layout="wide")

PRODUCT_FILE = Path(__file__).with_name("Product.csv")
REQUIRED_COLUMNS = {
    "product_id",
    "category",
    "brand",
    "material",
    "color",
    "size",
    "price",
    "features",
}
MODEL = "openai/gpt-oss-120b"


def load_products(uploaded_file=None):
    source = uploaded_file if uploaded_file is not None else PRODUCT_FILE
    products = pd.read_csv(source)
    missing_columns = REQUIRED_COLUMNS.difference(products.columns)
    if missing_columns:
        raise ValueError(
            "The product CSV is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )
    if products.empty:
        raise ValueError("The product CSV contains no products.")
    return products


def product_details(product):
    return (
        f"Product ID: {product['product_id']}\n"
        f"Category: {product['category']}\n"
        f"Brand: {product['brand']}\n"
        f"Material: {product['material']}\n"
        f"Color: {product['color']}\n"
        f"Size: {product['size']}\n"
        f"Price: {product['price']}\n"
        f"Features: {product['features']}"
    )


def get_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is not set. Add it to your environment or a .env file."
        )
    return Groq(api_key=api_key)


def parse_listing(response_text):
    content = response_text.strip()
    if content.startswith("```"):
        content = re.sub(r"^```(?:json)?\s*|\s*```$", "", content)
    listing = json.loads(content)
    if not isinstance(listing, dict):
        raise ValueError("The AI response must be a JSON object.")

    title = listing.get("title")
    description = listing.get("description")
    keywords = listing.get("keywords")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("The AI response did not contain a valid title.")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("The AI response did not contain a valid description.")
    if not isinstance(keywords, list) or len(keywords) != 5:
        raise ValueError("The AI response must contain exactly five keywords.")

    title = title.strip()
    description = description.strip()
    keywords = [str(keyword).strip() for keyword in keywords]
    if len(title) > 70:
        raise ValueError(f"Generated title is {len(title)} characters; maximum is 70.")
    description_words = len(description.split())
    if not 60 <= description_words <= 90:
        raise ValueError(
            f"Generated description is {description_words} words; it must be 60–90."
        )
    if any(not keyword for keyword in keywords):
        raise ValueError("The AI response contains an empty keyword.")
    return {
        "title": title,
        "description": description,
        "keywords": keywords,
    }


def generate_listing(client, product, tone):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You write accurate ecommerce product listings. Use only facts "
                    "provided about the product; do not invent specifications or "
                    "claims. Return valid JSON only, with keys title (string, at most "
                    "70 characters), description (string, 60 to 90 whitespace-"
                    "separated words), and keywords (an array of exactly 5 concise "
                    "search keywords)."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Write a {tone.lower()} product listing from these details:\n"
                    f"{product_details(product)}"
                ),
            },
        ],
        temperature=0.5,
    )
    content = response.choices[0].message.content
    if not content:
        raise ValueError("The AI returned an empty response.")
    return parse_listing(content)


def answer_product_question(client, product, question, tone):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful ecommerce product assistant. Answer clearly "
                    "in the requested tone using only the supplied product facts. "
                    "If a detail is not provided, say that it is not specified."
                ),
            },
            {
                "role": "user",
                "content": (
                    f"Tone: {tone}\nProduct details:\n{product_details(product)}\n\n"
                    f"Customer question: {question}"
                ),
            },
        ],
        temperature=0.5,
    )
    answer = response.choices[0].message.content
    if not answer:
        raise ValueError("The AI returned an empty response.")
    return answer


def make_comparison(product, listing):
    source_details = product_details(product)
    rows = [
        {
            "Content": "Title",
            "Before": "Not provided",
            "Before characters": 0,
            "Before words": 0,
            "After": listing["title"],
            "After characters": len(listing["title"]),
            "After words": len(listing["title"].split()),
        },
        {
            "Content": "Description",
            "Before": source_details,
            "Before characters": len(source_details),
            "Before words": len(source_details.split()),
            "After": listing["description"],
            "After characters": len(listing["description"]),
            "After words": len(listing["description"].split()),
        },
    ]
    return pd.DataFrame(rows)


def display_listing(product, listing):
    st.subheader("Generated product listing")
    st.markdown(f"**{listing['title']}**")
    st.caption(f"{len(listing['title'])}/70 title characters")
    st.write(listing["description"])
    st.caption(f"{len(listing['description'].split())} words (target: 60–90)")
    st.markdown("**Search keywords**")
    st.write(" · ".join(listing["keywords"]))
    st.markdown("**Before and after**")
    st.dataframe(make_comparison(product, listing), hide_index=True, use_container_width=True)


def listing_row(product, listing):
    row = product.to_dict()
    row["generated_title"] = listing["title"]
    row["generated_description"] = listing["description"]
    row["search_keywords"] = "; ".join(listing["keywords"])
    return row


st.title("🛍️ Product Listing Studio")
st.write(
    "Create polished product listings from your catalog, chat about product details, "
    "and export listings ready for upload."
)

uploaded_file = st.file_uploader(
    "Use the included Product.csv or upload a different product catalog",
    type="csv",
)

try:
    products = load_products(uploaded_file)
except (OSError, pd.errors.ParserError, UnicodeDecodeError, ValueError) as error:
    st.error(f"Could not load the product catalog: {error}")
    st.stop()

st.caption(f"{len(products)} products loaded")
product_options = products["product_id"].astype(str).tolist()
selected_id = st.selectbox("Choose a product", product_options)
product = products.loc[products["product_id"].astype(str) == selected_id].iloc[0]
tone = st.radio("Writing tone", ["Premium", "Friendly"], horizontal=True)

with st.expander("Product details", expanded=True):
    st.write(product_details(product))

if "generated_listings" not in st.session_state:
    st.session_state.generated_listings = {}
if "product_chat" not in st.session_state:
    st.session_state.product_chat = []

if st.button("Generate listing", type="primary"):
    try:
        with st.spinner("Creating your product listing..."):
            listing = generate_listing(get_client(), product, tone)
        st.session_state.generated_listings[selected_id] = listing_row(product, listing)
        st.session_state.last_listing = {
            "product": product.to_dict(),
            "listing": listing,
        }
    except (APIError, ValueError, json.JSONDecodeError) as error:
        st.error(f"Could not generate the listing: {error}")

last_listing = st.session_state.get("last_listing")
if last_listing:
    display_listing(
        pd.Series(last_listing["product"]),
        last_listing["listing"],
    )

st.divider()
st.subheader("Product chatbot")
st.write(f"Ask a question about **{selected_id}**, or ask it to help with the product.")

for message in st.session_state.product_chat:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about this product...")
if question:
    st.session_state.product_chat.append({"role": "user", "content": question})
    try:
        with st.spinner("Thinking..."):
            answer = answer_product_question(get_client(), product, question, tone)
        st.session_state.product_chat.append(
            {"role": "assistant", "content": answer}
        )
        st.rerun()
    except (APIError, ValueError) as error:
        st.error(f"Could not answer your question: {error}")

st.divider()
st.subheader("Bulk generation")
bulk_products = st.multiselect(
    "Select products to generate (leave empty to use the whole catalog)",
    product_options,
    help="Bulk generation makes one AI request per product.",
)
if st.button("Generate selected listings"):
    selected_products = (
        products.loc[products["product_id"].astype(str).isin(bulk_products)]
        if bulk_products
        else products
    )
    if selected_products.empty:
        st.warning("Select at least one product.")
    else:
        client = None
        bulk_results = []
        progress = st.progress(0, text="Preparing product listings...")
        try:
            client = get_client()
            for index, (_, bulk_product) in enumerate(selected_products.iterrows()):
                listing = generate_listing(client, bulk_product, tone)
                bulk_results.append(listing_row(bulk_product, listing))
                progress.progress(
                    (index + 1) / len(selected_products),
                    text=f"Generated {index + 1} of {len(selected_products)} listings",
                )
            st.session_state.bulk_results = pd.DataFrame(bulk_results)
        except (APIError, ValueError, json.JSONDecodeError) as error:
            st.error(
                f"Bulk generation stopped after {len(bulk_results)} products: {error}"
            )
            if bulk_results:
                st.session_state.bulk_results = pd.DataFrame(bulk_results)

if "bulk_results" in st.session_state:
    st.dataframe(st.session_state.bulk_results, hide_index=True, use_container_width=True)
    st.download_button(
        "Download generated listings as CSV",
        data=st.session_state.bulk_results.to_csv(index=False).encode("utf-8-sig"),
        file_name="generated_product_listings.csv",
        mime="text/csv",
    )
