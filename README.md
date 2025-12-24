# AI Web Scraping Agent

Simple AI-powered web scraping using ScrapeGraph AI Cloud API. Extract structured data from any website using natural language prompts - no complex setup required.

## 🎯 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Get your API key from scrapegraphai.com

# 3. Run the app
streamlit run app.py

# 4. Enter your API key in the sidebar and start scraping!
```

## ✨ Features

- 🚀 **Zero Setup** - No local dependencies, browsers, or models to install
- 🤖 **AI-Powered** - Uses natural language to describe what you want to extract
- 🎨 **Clean UI** - Simple Streamlit interface
- 📊 **Structured Output** - Get clean JSON results
- ☁️ **Cloud-Based** - Fully managed scraping infrastructure

## 📋 Requirements

- Python 3.8+
- ScrapeGraph AI API key ([Get one here](https://scrapegraphai.com))

## 🚀 Installation

**1. Clone the repository**

```bash
git clone https://github.com/sangeeta1205/ai_webscraping_agent
cd ai_webscraping_agent
```

**2. Create virtual environment (optional but recommended)**

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Get your API key**

- Sign up at [scrapegraphai.com](https://scrapegraphai.com)
- Get your API key from the dashboard

**5. Run the app**

```bash
streamlit run app.py
```

**6. Start scraping!**

- Open your browser (typically http://localhost:8501)
- Enter your API key in the sidebar
- Enter a website URL
- Describe what you want to extract
- Click "Scrape" and view results

## 💡 Use Cases

### E-commerce Scraping

Extract product information:
```
Prompt: "Extract product names, prices, and availability"
URL: https://example-store.com/products
```

### Content Aggregation

Extract article data:
```
Prompt: "Extract article title, author, date, and main content"
URL: https://news-site.com/article
```

### Lead Generation

Find contact information:
```
Prompt: "Find company names, emails, and phone numbers"
URL: https://directory.com/companies
```

### Competitive Intelligence

Monitor competitors:
```
Prompt: "Extract pricing, features, and updates"
URL: https://competitor.com/pricing
```

## 📁 Project Structure

```
ai_webscraping_agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example       # Example environment file
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## 🔧 How It Works

1. **Enter API Key** - Authenticate with ScrapeGraph AI Cloud
2. **Specify Target** - Provide the website URL to scrape
3. **Describe Data** - Use natural language to describe what to extract
4. **Get Results** - Receive structured JSON data instantly

The Cloud API handles all the complexity:
- Browser automation
- Anti-bot detection
- Data extraction
- Structure parsing
- Error handling

## 📊 What's Inside

### Dependencies

- **streamlit** - Web UI framework
- **scrapegraph-py** - ScrapeGraph AI Cloud SDK (simple API client)
- **python-dotenv** - Environment variable management

That's it! No heavy dependencies like Playwright, Selenium, or AI models.

## 🆚 Cloud vs Local Scraping

### This App Uses: Cloud API ☁️

**Pros:**
- ✅ Zero setup - works immediately
- ✅ No maintenance - always up to date
- ✅ Scales automatically
- ✅ Handles anti-bot detection
- ✅ Simple dependencies

**Cons:**
- ❌ Pay-per-use pricing
- ❌ Requires internet connection
- ❌ Data sent to third-party service

**Best for:** Most users, rapid prototyping, production apps with moderate volume

### Alternative: Local Library

For high-volume scraping or complete data privacy, you can use the local `scrapegraphai` library instead. However, this requires:
- Heavy dependencies (langchain, playwright, AI models)
- Complex setup and configuration
- Managing your own infrastructure
- Handling updates and compatibility issues

**Best for:** Enterprise scale (>10k pages/month), strict data privacy requirements

## ⚙️ Configuration

### Optional: Store API Key in Environment

Create a `.env` file:

```bash
cp .env.example .env
```

Edit `.env`:

```bash
SCRAPEGRAPH_API_KEY=your-actual-api-key-here
```

Then modify [app.py](app.py) to load from environment:

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key_default = os.getenv("SCRAPEGRAPH_API_KEY", "")

# In sidebar:
api_key_input = st.sidebar.text_input(
    "ScrapeGraph AI API Key",
    type="password",
    value=api_key_default,
    help="Get your API key from scrapegraphai.com"
)
```

## 🔒 Security Best Practices

- ✅ Never commit `.env` files (already in `.gitignore`)
- ✅ Use environment variables for API keys in production
- ✅ Rotate API keys regularly
- ✅ Use separate keys for dev/staging/production

## 🌟 Advanced Features

The ScrapeGraph AI Cloud API supports additional features:

### SmartScraper
Extract structured data using natural language (what this app uses)

### SearchScraper
AI-powered web search with structured results

### Markdownify
Convert webpages to clean markdown

### SmartCrawler
Crawl multiple pages intelligently

See the [API Documentation](https://docs.scrapegraphai.com) for more details.

## 🐛 Troubleshooting

### "Invalid API Key" Error
- Verify your API key at [scrapegraphai.com](https://scrapegraphai.com)
- Make sure there are no extra spaces
- Check if your account has credits

### "Connection Error"
- Check your internet connection
- Verify the URL is accessible
- Try a different website

### Empty Results
- Make your prompt more specific
- Check if the website has the data you're looking for
- Try a simpler prompt first

## 📖 Documentation

- **Cloud API Docs:** https://docs.scrapegraphai.com
- **Get API Key:** https://scrapegraphai.com
- **Streamlit Docs:** https://docs.streamlit.io

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is provided as-is for educational and commercial use.

## 🙏 Acknowledgments

Built with [ScrapeGraph AI Cloud API](https://scrapegraphai.com) - making web scraping simple and accessible.

---

**Need help?** Open an issue or check the [documentation](https://docs.scrapegraphai.com).
