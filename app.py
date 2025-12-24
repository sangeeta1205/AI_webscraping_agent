"""
AI-Powered Web Scraping Application
Built by Sangeeta - Intelligent data extraction using natural language
Powered by ScrapeGraph AI Cloud API for seamless scraping
"""

import streamlit as st
from scrapegraph_py import Client

# Configure page
st.set_page_config(
    page_title="AI Web Scraper",
    page_icon="🔍",
    layout="centered"
)

# Main title
st.title("🔍 AI Web Scraper")
st.markdown("### Extract data from any website using natural language")

st.caption(
    "Powered by ScrapeGraph AI Cloud • "
    "[Get your API key](https://scrapegraphai.com)"
)

# Sidebar for API configuration
with st.sidebar:
    st.header("⚙️ Configuration")

    api_key_input = st.text_input(
        "API Key",
        type="password",
        placeholder="Enter your ScrapeGraph AI key",
        help="Get your free API key from scrapegraphai.com"
    )

    if api_key_input:
        st.success("✓ Connected")

    st.markdown("---")
    st.markdown("### 📚 Resources")
    st.markdown("- [Get API Key](https://scrapegraphai.com)")
    st.markdown("- [Documentation](https://docs.scrapegraphai.com)")
    st.markdown("- [GitHub Repo](https://github.com/sangeeta1205/ai_webscraping_agent)")

# Check for API key
if not api_key_input:
    st.info("👈 Enter your API key in the sidebar to get started")
    st.markdown("""
    ### Getting Started

    1. Visit [scrapegraphai.com](https://scrapegraphai.com)
    2. Sign up for a free account
    3. Copy your API key from the dashboard
    4. Paste it in the sidebar
    """)
    st.stop()

# Initialize the scraping client
client = Client(api_key=api_key_input)

# Main scraping interface
st.divider()

# Two-column layout for inputs
col1, col2 = st.columns([2, 1])

with col1:
    url = st.text_input(
        "🌐 Target Website",
        placeholder="https://example.com/page",
        help="Enter the complete URL of the page to scrape"
    )

with col2:
    st.markdown("#### Quick Examples")
    example = st.selectbox(
        "Load example",
        ["Custom", "E-commerce", "Blog Article", "Contact Info"],
        label_visibility="collapsed"
    )

# User prompt
if example == "E-commerce":
    default_prompt = "Extract product name, price, and availability status"
elif example == "Blog Article":
    default_prompt = "Extract article title, author, publication date, and main content"
elif example == "Contact Info":
    default_prompt = "Find all email addresses and phone numbers"
else:
    default_prompt = ""

user_prompt = st.text_area(
    "💬 Extraction Instructions",
    value=default_prompt,
    placeholder="Describe what data you want to extract in natural language...",
    help="Be specific about what information you need",
    height=100
)

# Action button
scrape_btn = st.button("🚀 Start Scraping", type="primary", use_container_width=True)

if scrape_btn:
    # Validation
    if not url:
        st.error("⚠️ Please enter a website URL")
        st.stop()
    elif not user_prompt:
        st.error("⚠️ Please provide extraction instructions")
        st.stop()

    # Execute scraping
    try:
        with st.spinner(f"🔄 Analyzing {url}..."):
            # Call ScrapeGraph AI API
            response = client.smartscraper(
                website_url=url,
                user_prompt=user_prompt
            )

        # Display success and results
        st.success("✅ Data extracted successfully!")

        # Show results in expandable sections
        st.subheader("📊 Extracted Data")

        # JSON view
        with st.expander("View as JSON", expanded=True):
            st.json(response)

        # Raw text view
        with st.expander("View as Text"):
            st.code(str(response), language="python")

    except Exception as e:
        st.error(f"❌ Scraping failed: {str(e)}")
        st.info("**Troubleshooting Tips:**\n- Verify the URL is accessible\n- Check if your API key is valid\n- Ensure the website allows scraping")

# Help section
with st.expander("ℹ️ How to use this app"):
    st.markdown("""
    ### Steps:
    1. **Get your API key** from [scrapegraphai.com](https://scrapegraphai.com)

    2. **Enter your API key** in the sidebar

    3. **Enter the website URL** you want to scrape

    4. **Describe what to extract** using natural language
       - Example: "Extract all product names and prices"
       - Example: "Find contact information including emails and phone numbers"

    5. **Click Scrape** and wait for results

    ### Tips:
    - Be specific in your extraction prompt
    - Make sure the website is publicly accessible
    - The Cloud API handles all the complexity for you
    """)

# Footer
st.divider()
st.caption("Built with [ScrapeGraphAI Cloud API](https://scrapegraphai.com)")
