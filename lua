inventory-saas/
│
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── routes/
│   │    ├── auth.py
│   │    ├── products.py
│   │    ├── sales.py
│   │    ├── purchases.py
│   │    ├── reports.py
│   │    └── integrations.py
│   ├── services/
│   │    ├── pdf_service.py
│   │    ├── email_service.py
│   │    ├── accounting_service.py
│   │    └── ecommerce_service.py
│   ├── requirements.txt
│   └── config.py
│
├── frontend/ (React)
│   ├── src/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/api.js
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
│
├── mobile-app/ (React Native)
│   ├── screens/
│   ├── services/
│   └── App.js
│
└── docker-compose.yml
