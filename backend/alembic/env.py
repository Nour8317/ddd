from logging.config import fileConfig
from sqlalchemy import pool
from sqlalchemy import create_engine
from alembic import context
from backend.core.database import DATABASE_URL, Base
from app.models.raw_materials import RawMaterial
from app.models.paper_roll import PaperRoll
from app.models.adhesives_glue import AdhesivesGlue
from app.models.stitching_material import StitchingMaterial
from app.models.chemicals import Chemicals
from app.models.packaging import Packaging
from app.models.ink_and_solvents import InksandSolvents
from app.models.production_components import ProductionComponents
from app.models.employee import Employee
from app.models.employee_department import EmployeeDepartment
from app.models.department import Department
from app.models.client import ClientAccount
from app.models.american_box import AmericanBox
from app.models.sheet_carton import SheetCarton
from app.models.rolls import Rolls
from app.models.flut import Flut 
from app.models.job_order import JobOrder
from app.models.item_invoice import ItemInvoice
from app.models.supplier_invoices import invoice
from app.models.purchase_order import PurchaseOrder
# from app.models.job_order_item import JobOrderItem
from app.models.gsm import Gsm
from app.models.paper_type import PaperType
from app.models.client_job_orders import ClientJobOrder
from app.models.router_access import RouterAccess
from app.models.job_order_flut_rolls import JobOrderFlutRoll
from app.models.currency_accounts import CurrencyAccount
from app.models.american_box import AmericanBox
from app.models.accounting import Accounting
from app.models.chemicals import Chemicals
from app.models.client_job_orders import ClientJobOrder
from app.models.client import ClientAccount
from app.models.component_invoice import ComponentInvoice
from app.models.component_payment import ComponentPayment
from app.models.component_price_history import ComponentPriceHistory
from app.models.component_purchase_order import ComponentPurchaseOrder
from app.models.component import Component
from app.models.department import Department
from app.models.employee_department import EmployeeDepartment
from app.models.final_item_invoice import FinalItemInvoice
from app.models.flut_roll_paper_associations import FlutRollPaperAssociations
from app.models.flut import Flut
from app.models.forms import Form
from app.models.goods_received_note import GoodsReceivedNote
from app.models.gsm import Gsm
from app.models.item_invoice import ItemInvoice
from app.models.job_order_american_box import JobOrderAmericanBox
from app.models.job_order import JobOrder
from app.models.job_order_rolls import JobOrderRolls
from app.models.job_order_sheet_carton import JobOrderSheetCarton
from app.models.job_order_steps import JobOrderStep
from app.models.job_order import JobOrder
from app.models.order_portal import OrderPortal
from app.models.order_steps import OrderStep
from app.models.packing_list import PackingList
from app.models.packing_list_invoice import PackingListInvoice
from app.models.accounting import Accounting
from app.models.job_order_portal import JobOrderPortal
from app.models.packing_list_item import PackingListItem
from app.models.deduction_history import DeductionHistory
from app.models.paper_type import PaperType
from app.models.payment_methods import PaymentMethods
from app.models.payment_methods_attributes import PaymentMethodAttributes
from app.models.payments import FinalPayment
from app.models.Payment import Payment
from app.models.performa_invoice import PerformaInvoice
from app.models.product import Product
from app.models.production_components import ProductionComponents
from app.models.production_line import ProductionLine
from app.models.purchase_order import PurchaseOrder
from app.models.qc import QC
from app.models.raw_materials_summary import RawMaterialsSummary
from app.models.rolls import Rolls
from app.models.router_access import RouterAccess
from app.models.storage import Storage
from app.models.storage_batch import StorageBatch
from app.models.supplier import Supplier
from app.models.supplier_component import SupplierComponent
from app.models.supplier_currency_account import SupplierCurrencyAccount
from app.models.supplier_product import SupplierProduct
from app.models.tape import Tape
from app.models.tape_summary import TapeSummary
from app.models.ton_price_history import TonPriceHistory
from app.models.product import Product
from app.models.job_order_layers import JobOrderLayers
from app.models.supplier_invoices.invoice import Invoice
from app.models.supplier_invoices.invoice_file import InvoiceFile
from app.models.job_order_analytics import JobOrderAnalytics
# Alembic Config object
config = context.config

# Logging setup
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# point Alembic at your models metadata
target_metadata = Base.metadata

# --------------------------------------------------
# Include object function to ignore identity columns
def include_object(object, name, type_, reflected, compare_to):
    # Ignore id columns (identity primary keys)
    if type_ == "column" and name == "id":
        return False
    return True
# --------------------------------------------------

def run_migrations_offline() -> None:
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_object=include_object
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    connectable = create_engine(DATABASE_URL, poolclass=pool.NullPool)
    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_object=include_object
        )
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
