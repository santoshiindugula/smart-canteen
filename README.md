# 🍴 Smart Canteen

> An AI-powered smart food ordering and canteen management system built with Django.

## 📌 Overview

**Smart Canteen** is a web-based food ordering system designed for college canteens.

The system provides two separate perspectives:

- 👤 **Customer POV** — Browse food, manage cart, place orders, view order history, cancel eligible orders, and receive personalized food recommendations.
- 👑 **Admin POV** — Manage food items and orders through Django Admin.

The project also includes an intelligent recommendation engine that analyzes customer order history, food categories, and item popularity to recommend suitable food items.

---

## ✨ Features

### 👤 Customer POV

- 🔐 User authentication
- 🍴 View available food items
- 🛒 Add food items to cart
- 📦 Place orders
- 📋 View order history
- ❌ Cancel eligible orders
- 🤖 Get AI-powered food recommendations
- 🚪 Secure logout
- 💰 Automatic order total calculation

### 👑 Admin POV

- 🔑 Secure Django Admin access
- 🍴 Add new food items
- ✏️ Update food information
- 🗑️ Delete food items
- 🔄 Manage food availability
- 📦 View customer orders
- 🔄 Update order status
- 📊 Access canteen data

---

## 🤖 Recommendation System

Smart Canteen contains a recommendation engine designed to personalize food suggestions.

The recommendation system considers:

- Customer's previous orders
- Food ordering frequency
- Food category preferences
- Popularity of food items
- Availability of food items

### 🆕 New Customer

When a customer has no previous order history, the system recommends popular items from the available menu.

```text
New Customer
     ↓
No Previous Orders
     ↓
Check Food Popularity
     ↓
Check Available Items
     ↓
Rank Items
     ↓
Show Recommended Food
