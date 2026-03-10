# 🛒 ShopSphere – Scalable Marketplace with Recommendation Engine

ShopSphere is a **microservices-based e-commerce platform** designed to handle large product catalogs and high traffic while providing **personalized product recommendations**.  
The system integrates distributed search, event-driven architecture, and machine learning to enhance scalability and user experience.

---

## 🏗 Architecture

The platform follows a **Microservices Architecture**, where each service handles a specific functionality.

User → Frontend → API Gateway → Services

Services included:
- 🔐 Auth Service (Flask)
- 🔎 Product Search Service (FastAPI + Elasticsearch)
- 📦 Order Service (Django + Stripe)
- 🔄 Inventory Event Service (RabbitMQ)
- 🤖 Recommendation Engine (Collaborative Filtering)

---

## ⚙ Tech Stack

**Backend:** Python, Flask, FastAPI, Django  
**Search Engine:** Elasticsearch  
**Messaging Queue:** RabbitMQ  
**Machine Learning:** Pandas, Scikit-learn  
**Payment Gateway:** Stripe API  
**Frontend:** HTML, JavaScript  

---

## ✨ Features

- 👤 User Registration and Login  
- 🔍 Fast Product Search using Elasticsearch  
- 🛒 Shopping Cart and Checkout Flow  
- 💳 Secure Payment with Stripe  
- 📡 Event-driven Inventory Updates using RabbitMQ  
- 🤖 Personalized Product Recommendations  

---

## 📂 Project Structure

```
shopsphere/
auth_service/
product_service/
order_service/
inventory_events/
recommendation_service/
api_gateway/
frontend/
requirements.txt
README.md
```

---

## 🚀 Installation

Clone the repository and install dependencies.

```bash
git clone https://github.com/yourusername/shopsphere.git
cd shopsphere
pip install -r requirements.txt
```

Start required services.

```bash
elasticsearch
rabbitmq-server
```

Run the microservices.

```bash
python auth_service/app.py
uvicorn product_service.main:app --reload
python manage.py runserver
python api_gateway/app.py
```

Open the frontend.

```
frontend/index.html
```

---

## 🔗 Example API Endpoints

**Register User**  
`POST /register`

**Login**  
`POST /login`

**Add Product**  
`POST /add-product`

**Search Product**  
`GET /search?q=product_name`

---

## 🤖 Recommendation System

The recommendation engine uses **Collaborative Filtering** to suggest products based on user purchase behavior.

Example:  
Users who bought **iPhone** also bought **AirPods** and **Apple Watch**.

---

