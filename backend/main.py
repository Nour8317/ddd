from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from core.database import engine
from core.rate_limiting import limiter
from domains.admin.routers import (
    paper_type,
    gsm,
    tape_types,
    order_portal,
    payment_method_attributes,
    payment_methods,
    form
    )
from fastapi.staticfiles import StaticFiles
from domains.inventory.routers.production_components import (
    stitching_material,
    Chemicals,
    Packaging,
    Adhesives_Glue,
    Inks_and_Solvents,
    production_component,
)
from domains.inventory.routers.rolls_inventory import (
    raw_material_router,
    paper_rolls_router
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from domains.employee.routers import employee, department
from domains.client.routers import client_account
from domains.items.routers import american_box, flut, sheet_carton, rolls, order_steps
from domains.supplier.routers import (
        supplier,
        supplier_product,
        supplier_currency_account,
        ton_price_history,
        supplier_component,
        component_price_history,
        component_purchase_order,
        purchase_order, invoice,
        payment, goods_received_note,
        component, component_invoice, 
        component_payment
    )
from domains.job_order.routers import (
    job_order,
    job_order_items,
    production_line,

    )
from domains.inventory.routers.tapes import tape, tape_summary
from domains.langchain.routers import ai
from domains.admin.routers import order_portal, form
from domains.qc.routers import qc
from domains.storage_and_shipping.routers import storage
from domains.items.routers import (
    american_box,
    sheet_carton,
    rolls,
    flut
)
from domains.dashboard.routers import dashboard
from domains.inventory.routers.rolls_inventory.raw_materials_summary import router as raw_materials_summary_router
from domains.customer.routers import (
    accounting,
    currency_account,
    performa_invoice,
    item_invoice,
    final_item_invoice,
    payments
    )

from domains.supplier.routers import (
    purchase_order,
    invoice,
    payment,
    goods_received_note,
    supplier_product,
    supplier_currency_account,
    supplier,
    ton_price_history,
    product,
    component,
    component_invoice,
    component_payment,
    supplier_component,
    component_price_history,
    component_purchase_order,
    )
from domains.qc.routers import qc

app = FastAPI()

# app.mount("/uploads", StaticFiles(directory="app/static/uploads"), name="uploads")
# app.mount("/forms", StaticFiles(directory="app/static/forms"), name="forms")
# app.mount("/invoices", StaticFiles(directory="app/static/invoices"), name="invoices")
# app.mount("/payment", StaticFiles(directory="app/static/payment"), name="payment")
# app.mount("/final_item_invoices", StaticFiles(directory="app/static/final_item_invoices"), name="final_item_invoices")
# app.mount("/component_invoices", StaticFiles(directory="app/static/component_invoices"), name="component_invoices")
# app.mount("/component_payments", StaticFiles(directory="app/static/component_payments"), name="component_payments")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS","PATCH"],
    allow_headers=["*"],
)


def custom_openapi():
    if openapi_schema:
        return openapi_schema

    openapi_schema = get_openapi(
        title="Cartopack",
        version="1.0",
        description="API for Factory Management System",
        routes=app.routes,
    )

    openapi_schema["components"]["securitySchemes"] = {
        "OAuth2Password": {
            "type": "oauth2",
            "flows": {
                "password": {
                    "tokenUrl": "/employees/login/swagger",
                    "scopes": {}
                }
            }
        }
    }

    for path in openapi_schema["paths"].values():
        for method in path.values():
            method["security"] = [{"OAuth2Password": []}]

    openapi_schema = openapi_schema
    return openapi_schema

openapi = custom_openapi

app.include_router(employee.router, prefix="/employees", tags=["employees"])
app.include_router(client_account.router, prefix="/client", tags=["client"])
app.include_router(american_box.router, prefix="/american_box", tags=["american box"])
app.include_router(sheet_carton.router, prefix="/sheet_carton", tags=["sheet carton"])
app.include_router(rolls.router, prefix="/rolls", tags=["rolls"])
app.include_router(flut.router, prefix="/flut", tags=["flut"])
app.include_router(department.router, prefix="/department", tags=["department"])
app.include_router(raw_material_router, prefix="/raw-materials", tags=["raw materials"])
app.include_router(paper_rolls_router, prefix="/paper-rolls", tags=["paper rolls"])
app.include_router(stitching_material.router, prefix="/stitching-material", tags=["stitching material"])
app.include_router(Chemicals.router, prefix="/chemicals", tags=["chemicals"])
app.include_router(Packaging.router, prefix="/packaging", tags=["packaging"])
app.include_router(Adhesives_Glue.router, prefix="/adhesive-glue", tags=["adhesive glue"])
app.include_router(Inks_and_Solvents.router, prefix = "/inks-and-solvents", tags =["inks and solvents"])
app.include_router(production_component.router, prefix="/production-component", tags=["production component"])
app.include_router(gsm.router, prefix="/gsm", tags=["gsm"])
app.include_router(paper_type.router, prefix="/paper-type", tags=["paper type"])
app.include_router(job_order.router, prefix="/job_orders", tags=["Job Orders"])
app.include_router(tape.router, prefix="/tapes", tags=["Tapes"])
app.include_router(ai.router,prefix="/chatbot", tags=["chatbot"])
app.include_router(form.router, prefix="/form", tags=["Form"])
app.include_router(order_steps.router, prefix="/order_steps", tags=["order steps"])
app.include_router(raw_materials_summary_router, prefix="/raw-materials-summary", tags=["Raw Materials Summary"])
app.include_router(supplier_currency_account.router, prefix="/supplier-accounts", tags=["Supplier Currency Accounts"])
app.include_router(supplier_product.router, prefix="/supplier-products", tags=["Supplier Products"])
app.include_router(supplier.router, prefix="/suppliers", tags=["Suppliers"])
app.include_router(ton_price_history.router, prefix="/ton-price-history", tags=["Ton Price History"])
app.include_router(product.router, prefix="/products", tags=["Products"])
app.include_router(purchase_order.router, prefix="/purchase_orders", tags=["Purchase Orders"])
app.include_router(invoice.router, prefix="/supplier-invoices", tags=["Supplier Invoices"])
app.include_router(payment.router, prefix="/payments", tags=["Payments"])
app.include_router(goods_received_note.router, prefix="/goods-received-notes", tags=["Goods Received Notes"])
app.include_router(order_portal.router, prefix="/order-portal", tags=["Order Portal"])
app.include_router(component.router, prefix="/components", tags=["Components"])
app.include_router(component_invoice.router, prefix="/component-invoices", tags=["Component Invoices"])
app.include_router(component_payment.router, prefix="/component-payments", tags=["Component Payments"])
app.include_router(supplier_component.router, prefix="/supplier-components", tags=["Supplier Components"])
app.include_router(component_price_history.router, prefix="/component-price-history", tags=["Component Price History"])
app.include_router(component_purchase_order.router, prefix="/component-purchase-orders", tags=["Component Purchase Orders"])
app.include_router(production_line.router, prefix="/production-lines", tags=["Production Lines"])
app.include_router(accounting.router, prefix="/accounting",tags=["Accounting"])
app.include_router(currency_account.router, prefix="/currency-account", tags=["Currency Account"])
app.include_router(payment_methods.router, prefix="/payment-methods", tags=["Payment Methods"])
app.include_router(payment_method_attributes.router, prefix="/payment-method-attributes", tags=["Payment Method Attributes"])
app.include_router(item_invoice.router, prefix="/item-invoice", tags=["Item Invoice"])
app.include_router(performa_invoice.router, prefix="/performa-invoices",tags=["Performa Invoices"])
app.include_router(qc.router, prefix="/qc", tags=["QC"])
app.include_router(storage.router, prefix="/storage", tags=["Storage"])
app.include_router(tape_summary.router, prefix="/tape-summaries", tags=["Tape Summaries"])
app.include_router(job_order_items.router, prefix="/job-order-items", tags=["Job Order items"])
app.include_router(final_item_invoice.router, prefix="/final-item-invoices", tags=["Final Item Invoices"])
app.include_router(payments.router, prefix="/final-invoice-payments", tags=["Final Invoice Payments"])
app.include_router(dashboard.router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(tape_types.router, prefix="/tape-types", tags=["Tape Types"])
