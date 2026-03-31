# 🌐 Sairam's Web Scraper

A simple and clean Flask web app that lets you scrape text content from any website using HTML tags and optional class names, then download the results as a CSV file.

---

## ✨ Features

- Scrape any public webpage by URL
- Filter by HTML tag (e.g. `h1`, `p`, `div`)
- Optionally filter by CSS class name
- Download extracted text as a `.csv` file
- Clear error messages for invalid URLs, timeouts, and connection issues

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Scraping:** BeautifulSoup4, Requests
- **Frontend:** HTML, CSS (vanilla)

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SairamNalla-264/web-scraper-app.git
cd web-scraper-app
```

### 2. Install dependencies

```bash
pip install flask requests beautifulsoup4
```

### 3. Run the app

```bash
python app.py
```

Then open your browser and go to: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 📖 Usage

1. Enter the **full URL** of the page you want to scrape (e.g. `https://example.com`)
2. Enter the **HTML tag** to target (e.g. `p`, `h2`, `li`)
3. Optionally enter a **CSS class name** to narrow results
4. Click **Scrape and Save to CSV**
5. If results are found, click **Download CSV File**

---

## 📁 Project Structure

```
web_scraper_app/
├── app.py               # Flask backend
├── templates/
│   └── index.html       # Frontend UI
├── static/
│   └── style.css        # Styling
└── README.md
```

---

## 👤 Author

**Sairam Nalla** — [GitHub](https://github.com/SairamNalla-264)
