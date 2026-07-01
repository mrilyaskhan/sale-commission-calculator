# Salesperson Commission Calculator — Odoo 18 Module

A custom Odoo module that automatically calculates salesperson commissions
on confirmed sales orders using configurable **tiered/slab rates** —
no spreadsheets needed.

![Salesperson Commission Calculator Screenshot](static/description/screenshot.png)

## 🚀 Features

- **Commission Slabs** per salesperson (or global default)
  e.g. 0–5,000 SAR = 2%, 5,001–20,000 SAR = 3.5%, 20,001+ SAR = 5%
- Commission **auto-computed** on each confirmed Sale Order
- **Commission Records** dashboard: grouped by salesperson & month
- Manager can mark commissions as **"Paid"** with a payment date
- Smart filters: Due / Paid, Group by Salesperson / Month
- Full audit trail via chatter

## 🧩 Why this module?

Odoo has no built-in commission tracking. Most companies manage this in
Excel — which is error-prone and not linked to actual sales data. This
module automates the entire process, from rate configuration to payment
confirmation.

## ⚙️ Installation

```bash
cp -r sale_commission_calculator /path/to/odoo/addons/
# Odoo > Apps > Update Apps List > Install
# Then: Sales > Commissions > Commission Slabs
```

## 🛠 Tech Stack

- Odoo 18 (Python, ORM, QWeb/XML views)
- `sale_management` and `hr` as base dependencies
- Custom models, computed fields, security groups

## 📁 Module Structure

```
sale_commission_calculator/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── commission_slab.py
│   ├── commission_record.py
│   ├── sale_order.py
│   └── res_users.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── commission_slab_views.xml
    ├── sale_order_views.xml
    ├── commission_summary_views.xml
    └── commission_menus.xml
```

## 👤 Author

**Ilyas Khan** — Odoo & Python Developer (4+ years experience)

## 📄 License

LGPL-3
