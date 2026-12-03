# 3-cart-service

FastAPI shopping bag microservice listening on port `8002`.

## Dynamic Frontend Integration
When `3-cart-service` is not deployed, `1-frontend-service` displays `"Service Not Deployed Yet"` for Cart.
The moment ArgoCD deploys this service (`cart-service-svc:8002`), the storefront unlocks **Add to Bag** and live cart management automatically.

## Endpoints
- `GET /health`, `GET /ready`
- `GET /api/cart`, `POST /api/cart`, `DELETE /api/cart/{product_id}`, `DELETE /api/cart`
