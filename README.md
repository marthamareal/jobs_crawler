# Jobs Crawler

A web scraping project for collecting job listings from various websites, built with Scrapy and FastAPI.

## Tech Stack

### **Web Scraping Framework:**

- **Scrapy 2.13.3** - The main web scraping framework for Python
- **scrapy-splash 0.11.1** - For handling JavaScript-rendered content

### **Programming Language:**

- **Python 3.x** - The core programming language

### **Web Framework:**

- **FastAPI 0.118.0** - Modern, fast web framework for building APIs
- **Uvicorn 0.37.0** - ASGI server for running FastAPI applications

### **Database:**

- **PostgreSQL** - Indicated by `psycopg2==2.9.10` (PostgreSQL adapter for Python)
- **SQLAlchemy 2.0.43** - Python SQL toolkit and Object-Relational Mapping (ORM)

### **Data Processing & Parsing:**

- **lxml 6.0.2** - XML and HTML processing library
- **parsel 1.10.0** - CSS and XPath selectors for Scrapy
- **cssselect 1.3.0** - CSS selector support

### **HTTP & Networking:**

- **requests 2.32.5** - HTTP library for Python
- **Twisted 25.5.0** - Event-driven networking engine (used by Scrapy)
- **urllib3 2.5.0** - HTTP client library

### **Data Validation:**

- **Pydantic 2.11.9** - Data validation using Python type annotations

### **Additional Libraries:**

- **cryptography 46.0.2** - Cryptographic recipes and primitives
- **w3lib 2.3.1** - Web utilities for Scrapy
- **tldextract 5.3.0** - Domain name parsing

## Project Structure

This is a **jobs crawler** project that:

- Uses Scrapy to scrape job listings from websites (currently targeting remoteok.com)
- Has a FastAPI backend for serving the scraped data
- Uses PostgreSQL for data storage
- Follows Scrapy's standard project structure

The project is set up for web scraping job postings and likely serves them through a REST API built with FastAPI.

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Scrapy Spider

```bash
cd scrapy_jobs
scrapy crawl remoteok
```

### Running the FastAPI Server

```bash
uvicorn main:app --reload
```
