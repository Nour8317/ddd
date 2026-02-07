--
-- PostgreSQL database dump
--

-- Dumped from database version 17.6 (Debian 17.6-1.pgdg13+1)
-- Dumped by pg_dump version 17.5 (Ubuntu 17.5-1.pgdg24.04+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

ALTER TABLE IF EXISTS ONLY public.ton_price_history DROP CONSTRAINT IF EXISTS ton_price_history_supplier_product_id_fkey;
ALTER TABLE IF EXISTS ONLY public.tape DROP CONSTRAINT IF EXISTS tape_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.tape DROP CONSTRAINT IF EXISTS tape_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.tape DROP CONSTRAINT IF EXISTS tape_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_product DROP CONSTRAINT IF EXISTS supplier_product_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_product DROP CONSTRAINT IF EXISTS supplier_product_supplier_currenct_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_product DROP CONSTRAINT IF EXISTS supplier_product_product_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_currency_account DROP CONSTRAINT IF EXISTS supplier_currency_account_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_component DROP CONSTRAINT IF EXISTS supplier_component_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_component DROP CONSTRAINT IF EXISTS supplier_component_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_component DROP CONSTRAINT IF EXISTS supplier_component_last_price_updated_by_fkey;
ALTER TABLE IF EXISTS ONLY public.supplier_component DROP CONSTRAINT IF EXISTS supplier_component_component_id_fkey;
ALTER TABLE IF EXISTS ONLY public.storage DROP CONSTRAINT IF EXISTS storage_job_order_sheet_carton_id_fkey;
ALTER TABLE IF EXISTS ONLY public.storage DROP CONSTRAINT IF EXISTS storage_job_order_rolls_id_fkey;
ALTER TABLE IF EXISTS ONLY public.storage DROP CONSTRAINT IF EXISTS storage_job_order_american_box_id_fkey;
ALTER TABLE IF EXISTS ONLY public.storage_batch DROP CONSTRAINT IF EXISTS storage_batch_storage_id_fkey;
ALTER TABLE IF EXISTS ONLY public.stitching_material DROP CONSTRAINT IF EXISTS stitching_material_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.stitching_material DROP CONSTRAINT IF EXISTS stitching_material_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.stitching_material DROP CONSTRAINT IF EXISTS stitching_material_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.sheet_carton DROP CONSTRAINT IF EXISTS sheet_carton_form_id_fkey;
ALTER TABLE IF EXISTS ONLY public.sheet_carton DROP CONSTRAINT IF EXISTS sheet_carton_accounting_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.router_access DROP CONSTRAINT IF EXISTS router_access_department_id_fkey;
ALTER TABLE IF EXISTS ONLY public.rolls DROP CONSTRAINT IF EXISTS rolls_form_id_fkey;
ALTER TABLE IF EXISTS ONLY public.rolls DROP CONSTRAINT IF EXISTS rolls_accounting_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.raw_materials_summary DROP CONSTRAINT IF EXISTS raw_materials_summary_supp_id_fkey;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_summary_id_fkey;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.qc DROP CONSTRAINT IF EXISTS qc_sheet_carton_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.qc DROP CONSTRAINT IF EXISTS qc_rolls_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.qc DROP CONSTRAINT IF EXISTS qc_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.qc DROP CONSTRAINT IF EXISTS qc_american_box_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_supplier_product_id_fkey;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_product_id_fkey;
ALTER TABLE IF EXISTS ONLY public.production_line DROP CONSTRAINT IF EXISTS production_line_step_id_fkey;
ALTER TABLE IF EXISTS ONLY public.production_line DROP CONSTRAINT IF EXISTS production_line_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.performa_invoice DROP CONSTRAINT IF EXISTS performa_invoice_payment_type_fkey;
ALTER TABLE IF EXISTS ONLY public.performa_invoice DROP CONSTRAINT IF EXISTS performa_invoice_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.performa_invoice DROP CONSTRAINT IF EXISTS performa_invoice_accounting_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payments DROP CONSTRAINT IF EXISTS payments_payment_method_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payments DROP CONSTRAINT IF EXISTS payments_invoice_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payments DROP CONSTRAINT IF EXISTS payments_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payment DROP CONSTRAINT IF EXISTS payment_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payment DROP CONSTRAINT IF EXISTS payment_payment_method_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payment_method_attributes DROP CONSTRAINT IF EXISTS payment_method_attributes_payment_method_id_fkey;
ALTER TABLE IF EXISTS ONLY public.payment DROP CONSTRAINT IF EXISTS payment_invoice_id_fkey;
ALTER TABLE IF EXISTS ONLY public.paper_rolls DROP CONSTRAINT IF EXISTS paper_rolls_summary_id_fkey;
ALTER TABLE IF EXISTS ONLY public.paper_rolls DROP CONSTRAINT IF EXISTS paper_rolls_raw_id_fkey;
ALTER TABLE IF EXISTS ONLY public.paper_rolls DROP CONSTRAINT IF EXISTS paper_rolls_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.packing_list_item DROP CONSTRAINT IF EXISTS packing_list_item_packing_list_id_fkey;
ALTER TABLE IF EXISTS ONLY public.packing_list_invoice DROP CONSTRAINT IF EXISTS packing_list_invoice_packing_list_id_fkey;
ALTER TABLE IF EXISTS ONLY public.packaging DROP CONSTRAINT IF EXISTS packaging_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.packaging DROP CONSTRAINT IF EXISTS packaging_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.packaging DROP CONSTRAINT IF EXISTS packaging_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_steps DROP CONSTRAINT IF EXISTS order_steps_sheet_carton_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_steps DROP CONSTRAINT IF EXISTS order_steps_roll_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_steps DROP CONSTRAINT IF EXISTS order_steps_american_box_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_sheet_carton_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_rolls_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_client_id_fkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_american_box_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_steps DROP CONSTRAINT IF EXISTS job_order_steps_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_layers DROP CONSTRAINT IF EXISTS job_order_layers_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_sheet_carton_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_roll_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_paper_roll_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_flut_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_american_box_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_analytics DROP CONSTRAINT IF EXISTS job_order_analytics_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS item_invoice_payment_type_fkey;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS item_invoice_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.invoice DROP CONSTRAINT IF EXISTS invoice_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.invoice DROP CONSTRAINT IF EXISTS invoice_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.invoice DROP CONSTRAINT IF EXISTS invoice_purchase_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.invoice_file DROP CONSTRAINT IF EXISTS invoice_file_invoice_id_fkey;
ALTER TABLE IF EXISTS ONLY public.inks_and_solvents DROP CONSTRAINT IF EXISTS inks_and_solvents_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.inks_and_solvents DROP CONSTRAINT IF EXISTS inks_and_solvents_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.inks_and_solvents DROP CONSTRAINT IF EXISTS inks_and_solvents_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.goods_received_notes DROP CONSTRAINT IF EXISTS goods_received_notes_purchase_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.goods_received_notes DROP CONSTRAINT IF EXISTS goods_received_notes_product_id_fkey;
ALTER TABLE IF EXISTS ONLY public.goods_received_notes DROP CONSTRAINT IF EXISTS goods_received_notes_batch_no_fkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_user_id_fkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_paper_roll_id_fkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_job_order_layer_id_fkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_flute_id_fkey;
ALTER TABLE IF EXISTS ONLY public.job_order_portal DROP CONSTRAINT IF EXISTS fk_order_portal;
ALTER TABLE IF EXISTS ONLY public.job_order_portal DROP CONSTRAINT IF EXISTS fk_job_order;
ALTER TABLE IF EXISTS ONLY public.job_order_sheet_carton DROP CONSTRAINT IF EXISTS fk_jo_sc_job_order;
ALTER TABLE IF EXISTS ONLY public.job_order_sheet_carton DROP CONSTRAINT IF EXISTS fk_jo_sc_carton;
ALTER TABLE IF EXISTS ONLY public.job_order_rolls DROP CONSTRAINT IF EXISTS fk_jo_r_roll;
ALTER TABLE IF EXISTS ONLY public.job_order_rolls DROP CONSTRAINT IF EXISTS fk_jo_r_job_order;
ALTER TABLE IF EXISTS ONLY public.job_order_american_box DROP CONSTRAINT IF EXISTS fk_jo_ab_job_order;
ALTER TABLE IF EXISTS ONLY public.job_order_american_box DROP CONSTRAINT IF EXISTS fk_jo_ab_box;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS fk_invoice_jo_sc;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS fk_invoice_jo_roll;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS fk_invoice_jo_ab;
ALTER TABLE IF EXISTS ONLY public.flut DROP CONSTRAINT IF EXISTS fk_flut_sheetcarton;
ALTER TABLE IF EXISTS ONLY public.flut DROP CONSTRAINT IF EXISTS fk_flut_roll;
ALTER TABLE IF EXISTS ONLY public.flut DROP CONSTRAINT IF EXISTS fk_flut_americanbox;
ALTER TABLE IF EXISTS ONLY public.sheet_carton DROP CONSTRAINT IF EXISTS fk_client_sheet_carton;
ALTER TABLE IF EXISTS ONLY public.rolls DROP CONSTRAINT IF EXISTS fk_client_rolls;
ALTER TABLE IF EXISTS ONLY public.american_box DROP CONSTRAINT IF EXISTS fk_client_american_box;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_user_id_fkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_job_order_sheet_carton_id_fkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_job_order_rolls_id_fkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_job_order_american_box_id_fkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_client_id_fkey;
ALTER TABLE IF EXISTS ONLY public.employee_department DROP CONSTRAINT IF EXISTS employee_department_employee_id_fkey;
ALTER TABLE IF EXISTS ONLY public.employee_department DROP CONSTRAINT IF EXISTS employee_department_department_id_fkey;
ALTER TABLE IF EXISTS ONLY public.currency_account DROP CONSTRAINT IF EXISTS currency_account_client_id_fkey;
ALTER TABLE IF EXISTS ONLY public.currency_account DROP CONSTRAINT IF EXISTS currency_account_accounting_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_supplier_component_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_created_by_fkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_component_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_price_history DROP CONSTRAINT IF EXISTS component_price_history_supplier_component_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_price_history DROP CONSTRAINT IF EXISTS component_price_history_changed_by_fkey;
ALTER TABLE IF EXISTS ONLY public.component_payment DROP CONSTRAINT IF EXISTS component_payment_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_payment DROP CONSTRAINT IF EXISTS component_payment_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_payment DROP CONSTRAINT IF EXISTS component_payment_component_invoice_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_invoice DROP CONSTRAINT IF EXISTS component_invoice_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_invoice DROP CONSTRAINT IF EXISTS component_invoice_supp_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_invoice DROP CONSTRAINT IF EXISTS component_invoice_component_purchase_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.component_invoice DROP CONSTRAINT IF EXISTS component_invoice_component_id_fkey;
ALTER TABLE IF EXISTS ONLY public.client_job_orders DROP CONSTRAINT IF EXISTS client_job_orders_job_order_id_fkey;
ALTER TABLE IF EXISTS ONLY public.client_job_orders DROP CONSTRAINT IF EXISTS client_job_orders_client_id_fkey;
ALTER TABLE IF EXISTS ONLY public.chemicals DROP CONSTRAINT IF EXISTS chemicals_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.chemicals DROP CONSTRAINT IF EXISTS chemicals_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.chemicals DROP CONSTRAINT IF EXISTS chemicals_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.american_box DROP CONSTRAINT IF EXISTS american_box_form_id_fkey;
ALTER TABLE IF EXISTS ONLY public.american_box DROP CONSTRAINT IF EXISTS american_box_accounting_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.adhesives_glue DROP CONSTRAINT IF EXISTS adhesives_glue_supplier_id_fkey;
ALTER TABLE IF EXISTS ONLY public.adhesives_glue DROP CONSTRAINT IF EXISTS adhesives_glue_supplier_currency_account_id_fkey;
ALTER TABLE IF EXISTS ONLY public.adhesives_glue DROP CONSTRAINT IF EXISTS adhesives_glue_po_id_fkey;
ALTER TABLE IF EXISTS ONLY public.accounting DROP CONSTRAINT IF EXISTS accounting_client_account_id_fkey;
DROP TRIGGER IF EXISTS trigger_set_status_used ON public.paper_rolls;
DROP TRIGGER IF EXISTS trg_update_job_order_sheet_carton ON public.job_order_sheet_carton;
DROP TRIGGER IF EXISTS trg_update_job_order_rolls ON public.job_order_rolls;
DROP TRIGGER IF EXISTS trg_update_job_order_american_box ON public.job_order_american_box;
DROP TRIGGER IF EXISTS trg_sync_raw_material_summary_update ON public.raw_material;
DROP TRIGGER IF EXISTS tape_summary_trigger ON public.tape;
DROP TRIGGER IF EXISTS stitching_material_after_insert ON public.stitching_material;
DROP TRIGGER IF EXISTS set_timestamp_sheet_carton ON public.sheet_carton;
DROP TRIGGER IF EXISTS set_timestamp_rolls ON public.rolls;
DROP TRIGGER IF EXISTS set_timestamp_item_invoice ON public.item_invoice;
DROP TRIGGER IF EXISTS set_timestamp_flut ON public.flut;
DROP TRIGGER IF EXISTS set_timestamp_client_account ON public.client_account;
DROP TRIGGER IF EXISTS set_timestamp_american_box ON public.american_box;
DROP TRIGGER IF EXISTS packaging_after_insert ON public.packaging;
DROP TRIGGER IF EXISTS ink_after_insert ON public.inks_and_solvents;
DROP TRIGGER IF EXISTS chemicals_after_insert ON public.chemicals;
DROP TRIGGER IF EXISTS adhesives_after_insert ON public.adhesives_glue;
DROP INDEX IF EXISTS public.ux_production_joborder_step;
DROP INDEX IF EXISTS public.ix_tape_summary_id;
DROP INDEX IF EXISTS public.ix_tape_id;
DROP INDEX IF EXISTS public.ix_supplier_component_id;
DROP INDEX IF EXISTS public.ix_storage_id;
DROP INDEX IF EXISTS public.ix_storage_batch_id;
DROP INDEX IF EXISTS public.ix_stitching_material_id;
DROP INDEX IF EXISTS public.ix_router_access_id;
DROP INDEX IF EXISTS public.ix_qc_id;
DROP INDEX IF EXISTS public.ix_purchase_order_id;
DROP INDEX IF EXISTS public.ix_production_line_id;
DROP INDEX IF EXISTS public.ix_production_component_id;
DROP INDEX IF EXISTS public.ix_performa_invoice_id;
DROP INDEX IF EXISTS public.ix_payments_id;
DROP INDEX IF EXISTS public.ix_payment_methods_id;
DROP INDEX IF EXISTS public.ix_payment_method_attributes_id;
DROP INDEX IF EXISTS public.ix_payment_id;
DROP INDEX IF EXISTS public.ix_paper_type_id;
DROP INDEX IF EXISTS public.ix_paper_rolls_id;
DROP INDEX IF EXISTS public.ix_packing_list_item_id;
DROP INDEX IF EXISTS public.ix_packing_list_invoice_id;
DROP INDEX IF EXISTS public.ix_packing_list_id;
DROP INDEX IF EXISTS public.ix_packaging_id;
DROP INDEX IF EXISTS public.ix_order_steps_id;
DROP INDEX IF EXISTS public.ix_order_portal_id;
DROP INDEX IF EXISTS public.ix_job_orders_status_created_at;
DROP INDEX IF EXISTS public.ix_job_orders_status;
DROP INDEX IF EXISTS public.ix_job_orders_id;
DROP INDEX IF EXISTS public.ix_job_orders_created_at;
DROP INDEX IF EXISTS public.ix_job_order_steps_id;
DROP INDEX IF EXISTS public.ix_job_order_sheet_carton_status_created_at;
DROP INDEX IF EXISTS public.ix_job_order_sheet_carton_status;
DROP INDEX IF EXISTS public.ix_job_order_sheet_carton_id;
DROP INDEX IF EXISTS public.ix_job_order_sheet_carton_created_at;
DROP INDEX IF EXISTS public.ix_job_order_rolls_status_created_at;
DROP INDEX IF EXISTS public.ix_job_order_rolls_status;
DROP INDEX IF EXISTS public.ix_job_order_rolls_id;
DROP INDEX IF EXISTS public.ix_job_order_rolls_created_at;
DROP INDEX IF EXISTS public.ix_job_order_portal_id;
DROP INDEX IF EXISTS public.ix_job_order_layers_id;
DROP INDEX IF EXISTS public.ix_job_order_flut_rolls_id;
DROP INDEX IF EXISTS public.ix_job_order_analytics_id;
DROP INDEX IF EXISTS public.ix_job_order_american_box_status_created_at;
DROP INDEX IF EXISTS public.ix_job_order_american_box_status;
DROP INDEX IF EXISTS public.ix_job_order_american_box_id;
DROP INDEX IF EXISTS public.ix_job_order_american_box_created_at;
DROP INDEX IF EXISTS public.ix_item_invoice_id;
DROP INDEX IF EXISTS public.ix_invoice_id;
DROP INDEX IF EXISTS public.ix_invoice_file_id;
DROP INDEX IF EXISTS public.ix_inks_and_solvents_id;
DROP INDEX IF EXISTS public.ix_gsm_id;
DROP INDEX IF EXISTS public.ix_goods_received_notes_id;
DROP INDEX IF EXISTS public.ix_goods_received_notes_grn_number;
DROP INDEX IF EXISTS public.ix_form_id;
DROP INDEX IF EXISTS public.ix_flut_roll_paper_associations_id;
DROP INDEX IF EXISTS public.ix_final_item_invoice_id;
DROP INDEX IF EXISTS public.ix_currency_account_id;
DROP INDEX IF EXISTS public.ix_component_sku_code;
DROP INDEX IF EXISTS public.ix_component_purchase_order_id;
DROP INDEX IF EXISTS public.ix_component_price_history_id;
DROP INDEX IF EXISTS public.ix_component_payment_id;
DROP INDEX IF EXISTS public.ix_component_invoice_id;
DROP INDEX IF EXISTS public.ix_component_id;
DROP INDEX IF EXISTS public.ix_client_job_orders_id;
DROP INDEX IF EXISTS public.ix_chemicals_id;
DROP INDEX IF EXISTS public.ix_adhesives_glue_id;
DROP INDEX IF EXISTS public.ix_accounting_id;
ALTER TABLE IF EXISTS ONLY public.supplier DROP CONSTRAINT IF EXISTS uq_supplier_name_type;
ALTER TABLE IF EXISTS ONLY public.supplier_product DROP CONSTRAINT IF EXISTS uq_supplier_account_product;
ALTER TABLE IF EXISTS ONLY public.employee_department DROP CONSTRAINT IF EXISTS uix_employee_department;
ALTER TABLE IF EXISTS ONLY public.ton_price_history DROP CONSTRAINT IF EXISTS ton_price_history_pkey;
ALTER TABLE IF EXISTS ONLY public.tape_summary DROP CONSTRAINT IF EXISTS tape_summary_pkey;
ALTER TABLE IF EXISTS ONLY public.tape DROP CONSTRAINT IF EXISTS tape_pkey;
ALTER TABLE IF EXISTS ONLY public.supplier_product DROP CONSTRAINT IF EXISTS supplier_product_pkey;
ALTER TABLE IF EXISTS ONLY public.supplier DROP CONSTRAINT IF EXISTS supplier_pkey;
ALTER TABLE IF EXISTS ONLY public.supplier_currency_account DROP CONSTRAINT IF EXISTS supplier_currency_account_pkey;
ALTER TABLE IF EXISTS ONLY public.supplier_component DROP CONSTRAINT IF EXISTS supplier_component_pkey;
ALTER TABLE IF EXISTS ONLY public.supplier DROP CONSTRAINT IF EXISTS supplier_code_key;
ALTER TABLE IF EXISTS ONLY public.storage DROP CONSTRAINT IF EXISTS storage_pkey;
ALTER TABLE IF EXISTS ONLY public.storage_batch DROP CONSTRAINT IF EXISTS storage_batch_pkey;
ALTER TABLE IF EXISTS ONLY public.stitching_material DROP CONSTRAINT IF EXISTS stitching_material_pkey;
ALTER TABLE IF EXISTS ONLY public.sheet_carton DROP CONSTRAINT IF EXISTS sheet_carton_pkey;
ALTER TABLE IF EXISTS ONLY public.router_access DROP CONSTRAINT IF EXISTS router_access_pkey;
ALTER TABLE IF EXISTS ONLY public.rolls DROP CONSTRAINT IF EXISTS rolls_pkey;
ALTER TABLE IF EXISTS ONLY public.raw_materials_summary DROP CONSTRAINT IF EXISTS raw_materials_summary_pkey;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_serial_number_key;
ALTER TABLE IF EXISTS ONLY public.raw_material DROP CONSTRAINT IF EXISTS raw_material_pkey;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_po_number_key;
ALTER TABLE IF EXISTS ONLY public.purchase_order DROP CONSTRAINT IF EXISTS purchase_order_pkey;
ALTER TABLE IF EXISTS ONLY public.production_line DROP CONSTRAINT IF EXISTS production_line_pkey;
ALTER TABLE IF EXISTS ONLY public.production_component DROP CONSTRAINT IF EXISTS production_component_pkey;
ALTER TABLE IF EXISTS ONLY public.product DROP CONSTRAINT IF EXISTS product_sku_code_key;
ALTER TABLE IF EXISTS ONLY public.product DROP CONSTRAINT IF EXISTS product_pkey;
ALTER TABLE IF EXISTS ONLY public.performa_invoice DROP CONSTRAINT IF EXISTS performa_invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.payments DROP CONSTRAINT IF EXISTS payments_pkey;
ALTER TABLE IF EXISTS ONLY public.payment DROP CONSTRAINT IF EXISTS payment_pkey;
ALTER TABLE IF EXISTS ONLY public.payment_methods DROP CONSTRAINT IF EXISTS payment_methods_pkey;
ALTER TABLE IF EXISTS ONLY public.payment_method_attributes DROP CONSTRAINT IF EXISTS payment_method_attributes_pkey;
ALTER TABLE IF EXISTS ONLY public.paper_type DROP CONSTRAINT IF EXISTS paper_type_type_key;
ALTER TABLE IF EXISTS ONLY public.paper_type DROP CONSTRAINT IF EXISTS paper_type_pkey;
ALTER TABLE IF EXISTS ONLY public.paper_rolls DROP CONSTRAINT IF EXISTS paper_rolls_serial_number_key;
ALTER TABLE IF EXISTS ONLY public.paper_rolls DROP CONSTRAINT IF EXISTS paper_rolls_pkey;
ALTER TABLE IF EXISTS ONLY public.packing_list DROP CONSTRAINT IF EXISTS packing_list_pkey;
ALTER TABLE IF EXISTS ONLY public.packing_list_item DROP CONSTRAINT IF EXISTS packing_list_item_pkey;
ALTER TABLE IF EXISTS ONLY public.packing_list_invoice DROP CONSTRAINT IF EXISTS packing_list_invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.packaging DROP CONSTRAINT IF EXISTS packaging_pkey;
ALTER TABLE IF EXISTS ONLY public.order_steps DROP CONSTRAINT IF EXISTS order_steps_pkey;
ALTER TABLE IF EXISTS ONLY public.order_portal DROP CONSTRAINT IF EXISTS order_portal_pkey;
ALTER TABLE IF EXISTS ONLY public.job_orders DROP CONSTRAINT IF EXISTS job_orders_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_steps DROP CONSTRAINT IF EXISTS job_order_steps_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_sheet_carton DROP CONSTRAINT IF EXISTS job_order_sheet_carton_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_rolls DROP CONSTRAINT IF EXISTS job_order_rolls_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_portal DROP CONSTRAINT IF EXISTS job_order_portal_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_layers DROP CONSTRAINT IF EXISTS job_order_layers_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_flut_rolls DROP CONSTRAINT IF EXISTS job_order_flut_rolls_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_analytics DROP CONSTRAINT IF EXISTS job_order_analytics_pkey;
ALTER TABLE IF EXISTS ONLY public.job_order_analytics DROP CONSTRAINT IF EXISTS job_order_analytics_job_order_id_key;
ALTER TABLE IF EXISTS ONLY public.job_order_american_box DROP CONSTRAINT IF EXISTS job_order_american_box_pkey;
ALTER TABLE IF EXISTS ONLY public.item_invoice DROP CONSTRAINT IF EXISTS item_invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.invoice DROP CONSTRAINT IF EXISTS invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.invoice_file DROP CONSTRAINT IF EXISTS invoice_file_pkey;
ALTER TABLE IF EXISTS ONLY public.inks_and_solvents DROP CONSTRAINT IF EXISTS inks_and_solvents_pkey;
ALTER TABLE IF EXISTS ONLY public.gsm DROP CONSTRAINT IF EXISTS gsm_value_key;
ALTER TABLE IF EXISTS ONLY public.gsm DROP CONSTRAINT IF EXISTS gsm_pkey;
ALTER TABLE IF EXISTS ONLY public.goods_received_notes DROP CONSTRAINT IF EXISTS goods_received_notes_pkey;
ALTER TABLE IF EXISTS ONLY public.form DROP CONSTRAINT IF EXISTS form_pkey;
ALTER TABLE IF EXISTS ONLY public.flut_roll_paper_associations DROP CONSTRAINT IF EXISTS flut_roll_paper_associations_pkey;
ALTER TABLE IF EXISTS ONLY public.flut DROP CONSTRAINT IF EXISTS flut_pkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.final_item_invoice DROP CONSTRAINT IF EXISTS final_item_invoice_invoice_number_key;
ALTER TABLE IF EXISTS ONLY public.employee DROP CONSTRAINT IF EXISTS employee_pkey;
ALTER TABLE IF EXISTS ONLY public.employee DROP CONSTRAINT IF EXISTS employee_email_key;
ALTER TABLE IF EXISTS ONLY public.employee_department DROP CONSTRAINT IF EXISTS employee_department_pkey;
ALTER TABLE IF EXISTS ONLY public.department DROP CONSTRAINT IF EXISTS department_pkey;
ALTER TABLE IF EXISTS ONLY public.department DROP CONSTRAINT IF EXISTS department_name_key;
ALTER TABLE IF EXISTS ONLY public.currency_account DROP CONSTRAINT IF EXISTS customer_currency_account_pkey;
ALTER TABLE IF EXISTS ONLY public.component_purchase_order DROP CONSTRAINT IF EXISTS component_purchase_order_pkey;
ALTER TABLE IF EXISTS ONLY public.component_price_history DROP CONSTRAINT IF EXISTS component_price_history_pkey;
ALTER TABLE IF EXISTS ONLY public.component DROP CONSTRAINT IF EXISTS component_pkey;
ALTER TABLE IF EXISTS ONLY public.component_payment DROP CONSTRAINT IF EXISTS component_payment_pkey;
ALTER TABLE IF EXISTS ONLY public.component_invoice DROP CONSTRAINT IF EXISTS component_invoice_pkey;
ALTER TABLE IF EXISTS ONLY public.client_job_orders DROP CONSTRAINT IF EXISTS client_job_orders_pkey;
ALTER TABLE IF EXISTS ONLY public.client_account DROP CONSTRAINT IF EXISTS client_account_pkey;
ALTER TABLE IF EXISTS ONLY public.chemicals DROP CONSTRAINT IF EXISTS chemicals_pkey;
ALTER TABLE IF EXISTS ONLY public.american_box DROP CONSTRAINT IF EXISTS american_box_pkey;
ALTER TABLE IF EXISTS ONLY public.alembic_version DROP CONSTRAINT IF EXISTS alembic_version_pkc;
ALTER TABLE IF EXISTS ONLY public.adhesives_glue DROP CONSTRAINT IF EXISTS adhesives_glue_pkey;
ALTER TABLE IF EXISTS ONLY public.accounting DROP CONSTRAINT IF EXISTS accounting_pkey;
ALTER TABLE IF EXISTS public.ton_price_history ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.tape_summary ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.tape ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.supplier_product ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.supplier_currency_account ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.supplier_component ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.supplier ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.storage_batch ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.storage ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.stitching_material ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.sheet_carton ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.router_access ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.rolls ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.raw_materials_summary ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.raw_material ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.qc ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.purchase_order ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.production_line ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.product ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.performa_invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.payments ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.payment_methods ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.payment_method_attributes ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.payment ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.paper_type ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.paper_rolls ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.packing_list_item ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.packing_list_invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.packing_list ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.packaging ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.order_steps ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.order_portal ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_orders ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_steps ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_sheet_carton ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_rolls ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_portal ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_layers ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_flut_rolls ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_analytics ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.job_order_american_box ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.item_invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.invoice_file ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.inks_and_solvents ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.gsm ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.goods_received_notes ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.form ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.flut_roll_paper_associations ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.flut ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.final_item_invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.employee_department ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.employee ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.department ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.currency_account ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.component_purchase_order ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.component_price_history ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.component_payment ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.component_invoice ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.component ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.client_job_orders ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.client_account ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.chemicals ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.american_box ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.adhesives_glue ALTER COLUMN id DROP DEFAULT;
ALTER TABLE IF EXISTS public.accounting ALTER COLUMN id DROP DEFAULT;
DROP SEQUENCE IF EXISTS public.ton_price_history_id_seq;
DROP TABLE IF EXISTS public.ton_price_history;
DROP SEQUENCE IF EXISTS public.tape_summary_id_seq;
DROP TABLE IF EXISTS public.tape_summary;
DROP SEQUENCE IF EXISTS public.tape_id_seq;
DROP TABLE IF EXISTS public.tape;
DROP SEQUENCE IF EXISTS public.supplier_product_id_seq;
DROP TABLE IF EXISTS public.supplier_product;
DROP SEQUENCE IF EXISTS public.supplier_id_seq;
DROP SEQUENCE IF EXISTS public.supplier_currency_account_id_seq;
DROP TABLE IF EXISTS public.supplier_currency_account;
DROP SEQUENCE IF EXISTS public.supplier_component_id_seq;
DROP TABLE IF EXISTS public.supplier_component;
DROP TABLE IF EXISTS public.supplier;
DROP SEQUENCE IF EXISTS public.storage_id_seq;
DROP SEQUENCE IF EXISTS public.storage_batch_id_seq;
DROP TABLE IF EXISTS public.storage_batch;
DROP TABLE IF EXISTS public.storage;
DROP SEQUENCE IF EXISTS public.stitching_material_id_seq;
DROP TABLE IF EXISTS public.stitching_material;
DROP SEQUENCE IF EXISTS public.sheet_carton_id_seq;
DROP TABLE IF EXISTS public.sheet_carton;
DROP SEQUENCE IF EXISTS public.router_access_id_seq;
DROP TABLE IF EXISTS public.router_access;
DROP SEQUENCE IF EXISTS public.rolls_id_seq;
DROP TABLE IF EXISTS public.rolls;
DROP SEQUENCE IF EXISTS public.raw_materials_summary_id_seq;
DROP TABLE IF EXISTS public.raw_materials_summary;
DROP SEQUENCE IF EXISTS public.raw_material_id_seq;
DROP TABLE IF EXISTS public.raw_material;
DROP SEQUENCE IF EXISTS public.qc_id_seq;
DROP TABLE IF EXISTS public.qc;
DROP SEQUENCE IF EXISTS public.purchase_order_id_seq;
DROP TABLE IF EXISTS public.purchase_order;
DROP SEQUENCE IF EXISTS public.production_line_id_seq;
DROP TABLE IF EXISTS public.production_line;
DROP TABLE IF EXISTS public.production_component;
DROP SEQUENCE IF EXISTS public.product_id_seq;
DROP TABLE IF EXISTS public.product;
DROP SEQUENCE IF EXISTS public.performa_invoice_id_seq;
DROP TABLE IF EXISTS public.performa_invoice;
DROP SEQUENCE IF EXISTS public.payments_id_seq;
DROP TABLE IF EXISTS public.payments;
DROP SEQUENCE IF EXISTS public.payment_methods_id_seq;
DROP TABLE IF EXISTS public.payment_methods;
DROP SEQUENCE IF EXISTS public.payment_method_attributes_id_seq;
DROP TABLE IF EXISTS public.payment_method_attributes;
DROP SEQUENCE IF EXISTS public.payment_id_seq;
DROP TABLE IF EXISTS public.payment;
DROP SEQUENCE IF EXISTS public.paper_type_id_seq;
DROP TABLE IF EXISTS public.paper_type;
DROP SEQUENCE IF EXISTS public.paper_rolls_id_seq;
DROP TABLE IF EXISTS public.paper_rolls;
DROP SEQUENCE IF EXISTS public.packing_list_item_id_seq;
DROP TABLE IF EXISTS public.packing_list_item;
DROP SEQUENCE IF EXISTS public.packing_list_invoice_id_seq;
DROP TABLE IF EXISTS public.packing_list_invoice;
DROP SEQUENCE IF EXISTS public.packing_list_id_seq;
DROP TABLE IF EXISTS public.packing_list;
DROP SEQUENCE IF EXISTS public.packaging_id_seq;
DROP TABLE IF EXISTS public.packaging;
DROP SEQUENCE IF EXISTS public.order_steps_id_seq;
DROP TABLE IF EXISTS public.order_steps;
DROP SEQUENCE IF EXISTS public.order_portal_id_seq;
DROP TABLE IF EXISTS public.order_portal;
DROP SEQUENCE IF EXISTS public.job_orders_id_seq;
DROP TABLE IF EXISTS public.job_orders;
DROP SEQUENCE IF EXISTS public.job_order_steps_id_seq;
DROP TABLE IF EXISTS public.job_order_steps;
DROP SEQUENCE IF EXISTS public.job_order_sheet_carton_id_seq;
DROP TABLE IF EXISTS public.job_order_sheet_carton;
DROP SEQUENCE IF EXISTS public.job_order_rolls_id_seq;
DROP TABLE IF EXISTS public.job_order_rolls;
DROP SEQUENCE IF EXISTS public.job_order_portal_id_seq;
DROP TABLE IF EXISTS public.job_order_portal;
DROP SEQUENCE IF EXISTS public.job_order_layers_id_seq;
DROP TABLE IF EXISTS public.job_order_layers;
DROP SEQUENCE IF EXISTS public.job_order_flut_rolls_id_seq;
DROP TABLE IF EXISTS public.job_order_flut_rolls;
DROP SEQUENCE IF EXISTS public.job_order_analytics_id_seq;
DROP TABLE IF EXISTS public.job_order_analytics;
DROP SEQUENCE IF EXISTS public.job_order_american_box_id_seq;
DROP TABLE IF EXISTS public.job_order_american_box;
DROP SEQUENCE IF EXISTS public.item_invoice_id_seq;
DROP TABLE IF EXISTS public.item_invoice;
DROP SEQUENCE IF EXISTS public.invoice_id_seq;
DROP SEQUENCE IF EXISTS public.invoice_file_id_seq;
DROP TABLE IF EXISTS public.invoice_file;
DROP TABLE IF EXISTS public.invoice;
DROP SEQUENCE IF EXISTS public.inks_and_solvents_id_seq;
DROP TABLE IF EXISTS public.inks_and_solvents;
DROP SEQUENCE IF EXISTS public.gsm_id_seq;
DROP TABLE IF EXISTS public.gsm;
DROP SEQUENCE IF EXISTS public.goods_received_notes_id_seq;
DROP TABLE IF EXISTS public.goods_received_notes;
DROP SEQUENCE IF EXISTS public.form_id_seq;
DROP TABLE IF EXISTS public.form;
DROP SEQUENCE IF EXISTS public.flut_roll_paper_associations_id_seq;
DROP TABLE IF EXISTS public.flut_roll_paper_associations;
DROP SEQUENCE IF EXISTS public.flut_id_seq;
DROP TABLE IF EXISTS public.flut;
DROP SEQUENCE IF EXISTS public.final_item_invoice_id_seq;
DROP TABLE IF EXISTS public.final_item_invoice;
DROP SEQUENCE IF EXISTS public.employee_id_seq;
DROP SEQUENCE IF EXISTS public.employee_department_id_seq;
DROP TABLE IF EXISTS public.employee_department;
DROP TABLE IF EXISTS public.employee;
DROP SEQUENCE IF EXISTS public.department_id_seq;
DROP TABLE IF EXISTS public.department;
DROP SEQUENCE IF EXISTS public.customer_currency_account_id_seq;
DROP TABLE IF EXISTS public.currency_account;
DROP SEQUENCE IF EXISTS public.component_purchase_order_id_seq;
DROP TABLE IF EXISTS public.component_purchase_order;
DROP SEQUENCE IF EXISTS public.component_price_history_id_seq;
DROP TABLE IF EXISTS public.component_price_history;
DROP SEQUENCE IF EXISTS public.component_payment_id_seq;
DROP TABLE IF EXISTS public.component_payment;
DROP SEQUENCE IF EXISTS public.component_invoice_id_seq;
DROP TABLE IF EXISTS public.component_invoice;
DROP SEQUENCE IF EXISTS public.component_id_seq;
DROP TABLE IF EXISTS public.component;
DROP SEQUENCE IF EXISTS public.client_job_orders_id_seq;
DROP TABLE IF EXISTS public.client_job_orders;
DROP SEQUENCE IF EXISTS public.client_account_id_seq;
DROP TABLE IF EXISTS public.client_account;
DROP SEQUENCE IF EXISTS public.chemicals_id_seq;
DROP TABLE IF EXISTS public.chemicals;
DROP SEQUENCE IF EXISTS public.american_box_id_seq;
DROP TABLE IF EXISTS public.american_box;
DROP TABLE IF EXISTS public.alembic_version;
DROP SEQUENCE IF EXISTS public.adhesives_glue_id_seq;
DROP TABLE IF EXISTS public.adhesives_glue;
DROP SEQUENCE IF EXISTS public.accounting_id_seq;
DROP TABLE IF EXISTS public.accounting;
DROP FUNCTION IF EXISTS public.upsert_production_component(p_component text, p_material_name text, p_material_type text, p_quantity integer, p_weight double precision, p_color text, p_color_code text, p_dimensions double precision);
DROP FUNCTION IF EXISTS public.update_timestamp();
DROP FUNCTION IF EXISTS public.update_tape_summary();
DROP FUNCTION IF EXISTS public.update_serial_number();
DROP FUNCTION IF EXISTS public.update_modified_column();
DROP FUNCTION IF EXISTS public.update_customer_receipt_balance();
DROP FUNCTION IF EXISTS public.trg_stitching_material_to_production_component();
DROP FUNCTION IF EXISTS public.trg_packaging_to_production_component();
DROP FUNCTION IF EXISTS public.trg_ink_to_production_component();
DROP FUNCTION IF EXISTS public.trg_chemicals_to_production_component();
DROP FUNCTION IF EXISTS public.trg_adhesives_to_production_component();
DROP FUNCTION IF EXISTS public.sync_stitching_material();
DROP FUNCTION IF EXISTS public.sync_raw_material_summary_update();
DROP FUNCTION IF EXISTS public.sync_raw_material_summary();
DROP FUNCTION IF EXISTS public.sync_packaging();
DROP FUNCTION IF EXISTS public.sync_inks_and_solvents();
DROP FUNCTION IF EXISTS public.sync_chemicals();
DROP FUNCTION IF EXISTS public.sync_adhesives_glue();
DROP FUNCTION IF EXISTS public.set_status_used_when_weight_zero();
DROP FUNCTION IF EXISTS public.merge_raw_material();
DROP FUNCTION IF EXISTS public.check_and_set_paid_status();
-- *not* dropping schema, since initdb creates it
--
-- Name: public; Type: SCHEMA; Schema: -; Owner: -
--

-- *not* creating schema, since initdb creates it


--
-- Name: check_and_set_paid_status(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.check_and_set_paid_status() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF NEW.outstanding_balance IS DISTINCT FROM OLD.outstanding_balance THEN
        IF NEW.outstanding_balance = 0 THEN
            NEW.payment_status = 'Paid';
            NEW.updated_at = CURRENT_TIMESTAMP;
        END IF;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: merge_raw_material(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.merge_raw_material() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    UPDATE raw_material
    SET quantity = quantity + NEW.quantity,
        received_at = NEW.received_at,
        job_order_id = NEW.job_order_id
    WHERE LOWER(category) = LOWER(NEW.category)
      AND LOWER(supplier_name) = LOWER(NEW.supplier_name)
      AND LOWER(degree) = LOWER(NEW.degree)
      AND LOWER(paper_type) = LOWER(NEW.paper_type)
      AND roll_width = NEW.roll_width
      AND gsm = NEW.gsm
      AND LOWER(color) = LOWER(NEW.color);

    IF FOUND THEN
        RETURN NULL;  -- Don't insert, row updated
    END IF;

    RETURN NEW;  -- No match found, insert normally
END;
$$;


--
-- Name: set_status_used_when_weight_zero(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.set_status_used_when_weight_zero() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF NEW.weight = 0 THEN
        NEW.status := 'used';
    END IF;
    RETURN NEW;
END;
$$;


--
-- Name: sync_adhesives_glue(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_adhesives_glue() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- When a new adhesive glue record is added
    IF (TG_OP = 'INSERT') THEN
        INSERT INTO production_component (
            component,
            material_name,
            material_type,
            weight,
            quantity,
            updated_at,
            dimensions
        )
        VALUES (
            'adhesive glue',
            NEW.material_name,
            NEW.material_type,
            NEW.weight,
            NEW.quantity,
            NOW(),
            0
        )
        ON CONFLICT (component, material_name, material_type, dimensions)
        DO UPDATE SET
            weight = production_component.weight + EXCLUDED.weight,
            quantity = production_component.quantity + EXCLUDED.quantity,
            updated_at = NOW();

    -- When an existing adhesive glue record is updated (increase or decrease)
    ELSIF (TG_OP = 'UPDATE') THEN
        UPDATE production_component
        SET
            weight = weight + (NEW.weight - OLD.weight),
            quantity = quantity + (NEW.quantity - OLD.quantity),
            updated_at = NOW()
        WHERE component = 'adhesive glue'
          AND material_name = NEW.material_name
          AND material_type = NEW.material_type
          AND dimensions = 0;

    -- When an adhesive glue record is deleted
    ELSIF (TG_OP = 'DELETE') THEN
        UPDATE production_component
        SET
            weight = weight - OLD.weight,
            quantity = quantity - OLD.quantity,
            updated_at = NOW()
        WHERE component = 'adhesive glue'
          AND material_name = OLD.material_name
          AND material_type = OLD.material_type
          AND dimensions = 0;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: sync_chemicals(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_chemicals() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- When a new chemical is added
    IF (TG_OP = 'INSERT') THEN
        INSERT INTO production_component (
            component,
            material_name,
            material_type,
            weight,
            quantity,
            updated_at,
            dimensions
        )
        VALUES (
            'chemicals',
            NEW.material_name,
            NEW.material_type,
            NEW.weight,
            NEW.quantity,
            NOW(),
            0
        )
        ON CONFLICT (component, material_name, material_type, dimensions)
        DO UPDATE SET
            weight = production_component.weight + EXCLUDED.weight,
            quantity = production_component.quantity + EXCLUDED.quantity,
            updated_at = NOW();

    -- When existing chemical data changes (increase or decrease)
    ELSIF (TG_OP = 'UPDATE') THEN
        UPDATE production_component
        SET
            weight = weight + (NEW.weight - OLD.weight),
            quantity = quantity + (NEW.quantity - OLD.quantity),
            updated_at = NOW()
        WHERE component = 'chemicals'
          AND material_name = NEW.material_name
          AND material_type = NEW.material_type
          AND dimensions = 0;

    -- When a chemical record is deleted
    ELSIF (TG_OP = 'DELETE') THEN
        UPDATE production_component
        SET
            weight = weight - OLD.weight,
            quantity = quantity - OLD.quantity,
            updated_at = NOW()
        WHERE component = 'chemicals'
          AND material_name = OLD.material_name
          AND material_type = OLD.material_type
          AND dimensions = 0;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: sync_inks_and_solvents(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_inks_and_solvents() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- When a new ink or solvent record is added
    IF (TG_OP = 'INSERT') THEN
        INSERT INTO production_component (
            component,
            material_name,
            material_type,
            weight,
            quantity,
            updated_at,
            dimensions
        )
        VALUES (
            'inks and solvents',
            NEW.material_name,
            NEW.material_type,
            NEW.weight,
            NEW.quantity,
            NOW(),
            0
        )
        ON CONFLICT (component, material_name, material_type, dimensions)
        DO UPDATE SET
            weight = production_component.weight + EXCLUDED.weight,
            quantity = production_component.quantity + EXCLUDED.quantity,
            updated_at = NOW();

    -- When the record is updated (increase or decrease)
    ELSIF (TG_OP = 'UPDATE') THEN
        UPDATE production_component
        SET
            weight = weight + (NEW.weight - OLD.weight),
            quantity = quantity + (NEW.quantity - OLD.quantity),
            updated_at = NOW()
        WHERE component = 'inks and solvents'
          AND material_name = NEW.material_name
          AND material_type = NEW.material_type
          AND dimensions = 0;

    -- When a record is deleted
    ELSIF (TG_OP = 'DELETE') THEN
        UPDATE production_component
        SET
            weight = weight - OLD.weight,
            quantity = quantity - OLD.quantity,
            updated_at = NOW()
        WHERE component = 'inks and solvents'
          AND material_name = OLD.material_name
          AND material_type = OLD.material_type
          AND dimensions = 0;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: sync_packaging(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_packaging() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- When a new packaging record is added
    IF (TG_OP = 'INSERT') THEN
        INSERT INTO production_component (
            component,
            material_name,
            material_type,
            weight,
            quantity,
            updated_at,
            dimensions
        )
        VALUES (
            'packaging',
            NEW.material_name,
            NEW.material_type,
            NEW.weight,
            NEW.quantity,
            NOW(),
            0
        )
        ON CONFLICT (component, material_name, material_type, dimensions)
        DO UPDATE SET
            weight = production_component.weight + EXCLUDED.weight,
            quantity = production_component.quantity + EXCLUDED.quantity,
            updated_at = NOW();

    -- When a packaging record is updated (increase or decrease)
    ELSIF (TG_OP = 'UPDATE') THEN
        UPDATE production_component
        SET
            weight = weight + (NEW.weight - OLD.weight),
            quantity = quantity + (NEW.quantity - OLD.quantity),
            updated_at = NOW()
        WHERE component = 'packaging'
          AND material_name = NEW.material_name
          AND material_type = NEW.material_type
          AND dimensions = 0;

    -- When a packaging record is deleted
    ELSIF (TG_OP = 'DELETE') THEN
        UPDATE production_component
        SET
            weight = weight - OLD.weight,
            quantity = quantity - OLD.quantity,
            updated_at = NOW()
        WHERE component = 'packaging'
          AND material_name = OLD.material_name
          AND material_type = OLD.material_type
          AND dimensions = 0;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: sync_raw_material_summary(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_raw_material_summary() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
DECLARE
    v_summary_id INT;
BEGIN

    -- Try to update existing summary row based on supp_id + key fields
    UPDATE raw_materials_summary
    SET quantity = quantity + NEW.quantity,
        weight = COALESCE(weight, 0) + COALESCE(NEW.weight, 0)
    WHERE supp_id = NEW.supplier_id
      AND category = NEW.category
      AND degree = NEW.degree
      AND paper_type = NEW.paper_type
      AND roll_width = NEW.roll_width
      AND gsm = NEW.gsm
    RETURNING id INTO v_summary_id;

    -- If no row updated, insert a new summary row
    IF NOT FOUND THEN
        INSERT INTO raw_materials_summary (
            category, supp_id, degree, paper_type,
            roll_width, gsm, quantity, weight
        ) VALUES (
            NEW.category, NEW.supplier_id, NEW.degree, NEW.paper_type,
            NEW.roll_width, NEW.gsm, NEW.quantity, NEW.weight
        )
        RETURNING id INTO v_summary_id;
    END IF;

    -- Update raw_material with summary_id
    UPDATE raw_material
    SET summary_id = v_summary_id
    WHERE id = NEW.id;

    RETURN NEW;
END;
$$;


--
-- Name: sync_raw_material_summary_update(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_raw_material_summary_update() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN

    UPDATE raw_materials_summary
    SET quantity = quantity - OLD.quantity + NEW.quantity,
        weight = COALESCE(weight, 0) - COALESCE(OLD.weight, 0) + COALESCE(NEW.weight, 0)
    WHERE category = NEW.category
      AND supplier_name = NEW.supplier_name
      AND degree = NEW.degree
      AND paper_type = NEW.paper_type
      AND roll_width = NEW.roll_width
      AND gsm = NEW.gsm;

    RETURN NEW;
END;
$$;


--
-- Name: sync_stitching_material(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.sync_stitching_material() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF (TG_OP = 'INSERT') THEN
        INSERT INTO production_component (
            component,
            material_name,
            material_type,
            weight,
            quantity,
            updated_at
        )
        VALUES (
            'stitching material',
            NEW.material_name,
            NEW.material_type,
            NEW.weight,
            NEW.quantity,
            NOW()
        )
        ON CONFLICT (material_name, material_type)
        DO UPDATE SET
            weight = production_component.weight + EXCLUDED.weight,
            quantity = production_component.quantity + EXCLUDED.quantity,
            updated_at = NOW();

    ELSIF (TG_OP = 'UPDATE') THEN
        UPDATE production_component
        SET
            weight = weight + (NEW.weight - OLD.weight),
            quantity = quantity + (NEW.quantity - OLD.quantity),
            updated_at = NOW()
        WHERE material_name = NEW.material_name
          AND material_type = NEW.material_type;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: trg_adhesives_to_production_component(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.trg_adhesives_to_production_component() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    PERFORM upsert_production_component(
        'adhesive glue',
        NEW.material_name,
        NEW.material_type,
        NEW.quantity,
        NEW.weight,
        NULL,  
        NULL,  
        NULL  
    );
    RETURN NEW;
END;
$$;


--
-- Name: trg_chemicals_to_production_component(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.trg_chemicals_to_production_component() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    PERFORM upsert_production_component(
        'chemicals',
        NEW.material_name,
        NEW.material_type,
        NEW.quantity,
        NEW.weight,
        NULL,  
        NULL,  
        NULL  
    );
    RETURN NEW;
END;
$$;


--
-- Name: trg_ink_to_production_component(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.trg_ink_to_production_component() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    PERFORM upsert_production_component(
        'inks and solvents',
        NEW.material_name,
        NEW.material_type,
        NEW.quantity,
        NEW.weight,
        NEW.color,
        NEW.color_code,
        NULL  
    );
    RETURN NEW;
END;
$$;


--
-- Name: trg_packaging_to_production_component(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.trg_packaging_to_production_component() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    PERFORM upsert_production_component(
        'packaging',
        NEW.material_name,
        NEW.material_type,
        NEW.quantity,
        NEW.weight,
        NULL,          
        NULL,          
        NEW.dimensions
    );
    RETURN NEW;
END;
$$;


--
-- Name: trg_stitching_material_to_production_component(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.trg_stitching_material_to_production_component() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    PERFORM upsert_production_component(
        'stitching material',
        NEW.material_name,
        NEW.material_type,
        NEW.quantity,
        NEW.weight,
        NULL,  
        NULL,  
        NULL  
    );
    RETURN NEW;
END;
$$;


--
-- Name: update_customer_receipt_balance(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_customer_receipt_balance() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- Update the outstanding balance by subtracting the new receipt amount
    UPDATE public.customer_account_metrics
    SET outstanding_balance = outstanding_balance - NEW.amount_received,
        updated_at = CURRENT_TIMESTAMP
    WHERE customer_currency_account_id = NEW.customer_currency_account_id;

    -- Return the new row (required for a trigger function)
    RETURN NEW;
END;
$$;


--
-- Name: update_modified_column(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_modified_column() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
   NEW.updated_at = NOW();
   RETURN NEW;
END;
$$;


--
-- Name: update_serial_number(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_serial_number() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF TG_OP = 'INSERT' OR TG_OP = 'UPDATE' THEN
        NEW.serial_number := (SELECT serial_number 
                              FROM paper_rolls 
                              WHERE id = NEW.paper_roll_id);
        RETURN NEW;
    END IF;

    IF TG_OP = 'DELETE' THEN
        RETURN OLD;
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: update_tape_summary(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_tape_summary() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    -- Handle DELETE: recalculate or zero out totals
    IF (TG_OP = 'DELETE') THEN
        UPDATE tape_summary
        SET
            total_quantity = COALESCE((
                SELECT SUM(quantity)
                FROM tape
                WHERE item = OLD.item
                  AND width = OLD.width
                  AND thickness = OLD.thickness
                  AND length = OLD.length
            ), 0),
            total_gross_weight = COALESCE((
                SELECT SUM(gross_weight)
                FROM tape
                WHERE item = OLD.item
                  AND width = OLD.width
                  AND thickness = OLD.thickness
                  AND length = OLD.length
            ), 0)
        WHERE item = OLD.item
          AND width = OLD.width
          AND thickness = OLD.thickness
          AND length = OLD.length;

        RETURN OLD;
    END IF;

    -- Handle INSERT or UPDATE
    IF EXISTS (
        SELECT 1 FROM tape_summary
        WHERE item = NEW.item
          AND width = NEW.width
          AND thickness = NEW.thickness
          AND length = NEW.length
    ) THEN
        -- Update existing summary row
        UPDATE tape_summary
        SET
            total_quantity = COALESCE((
                SELECT SUM(quantity)
                FROM tape
                WHERE item = NEW.item
                  AND width = NEW.width
                  AND thickness = NEW.thickness
                  AND length = NEW.length
            ), 0),
            total_gross_weight = COALESCE((
                SELECT SUM(gross_weight)
                FROM tape
                WHERE item = NEW.item
                  AND width = NEW.width
                  AND thickness = NEW.thickness
                  AND length = NEW.length
            ), 0)
        WHERE item = NEW.item
          AND width = NEW.width
          AND thickness = NEW.thickness
          AND length = NEW.length;

    ELSE
        -- Insert a new summary row if it doesn't exist
        INSERT INTO tape_summary (
            item,
            width,
            thickness,
            length,
            total_quantity,
            total_gross_weight
        )
        VALUES (
            NEW.item,
            NEW.width,
            NEW.thickness,
            NEW.length,
            NEW.quantity,
            NEW.gross_weight
        );
    END IF;

    RETURN NEW;
END;
$$;


--
-- Name: update_timestamp(); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.update_timestamp() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
   NEW.updated_at = NOW();
   RETURN NEW;
END;
$$;


--
-- Name: upsert_production_component(text, text, text, integer, double precision, text, text, double precision); Type: FUNCTION; Schema: public; Owner: -
--

CREATE FUNCTION public.upsert_production_component(p_component text, p_material_name text, p_material_type text, p_quantity integer, p_weight double precision, p_color text DEFAULT NULL::text, p_color_code text DEFAULT NULL::text, p_dimensions double precision DEFAULT NULL::double precision) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
    IF p_color IS NOT NULL OR p_color_code IS NOT NULL THEN
        UPDATE production_component
        SET quantity = quantity + p_quantity,
            weight = weight + p_weight,
            updated_at = NOW()
        WHERE component = p_component
 AND material_name = p_material_name
          AND material_type = p_material_type
          AND color = p_color
          AND color_code = p_color_code;

        IF NOT FOUND THEN
            INSERT INTO production_component(component, material_name, material_type, quantity, weight, color, color_code, updated_at)
            VALUES (p_component, p_material_name, p_material_type, p_quantity, p_weight, p_color, p_color_code, NOW());
        END IF;

    ELSIF p_dimensions IS NOT NULL THEN
        UPDATE production_component
        SET quantity = quantity + p_quantity,
            weight = weight + p_weight,
            updated_at = NOW()
        WHERE component = p_component
 AND material_name = p_material_name
          AND material_type = p_material_type
          AND dimensions = p_dimensions;

        IF NOT FOUND THEN
            INSERT INTO production_component(component, material_name, material_type, quantity, weight, dimensions, updated_at)
            VALUES (p_component, p_material_name, p_material_type, p_quantity, p_weight, p_dimensions, NOW());
        END IF;

    ELSE
        UPDATE production_component
        SET quantity = quantity + p_quantity,
            weight = weight + p_weight,
            updated_at = NOW()
        WHERE component = p_component
 AND material_name = p_material_name
          AND material_type = p_material_type;

        IF NOT FOUND THEN
            INSERT INTO production_component(component, material_name, material_type, quantity, weight, updated_at)
            VALUES (p_component, p_material_name, p_material_type, p_quantity, p_weight, NOW());
        END IF;

    END IF;
END;
$$;


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: accounting; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.accounting (
    id integer NOT NULL,
    client_account_id integer,
    tax_code character varying(255),
    billing_address character varying(500),
    shipping_address character varying(500),
    additional_attributes jsonb,
    created_by integer,
    created_at timestamp without time zone DEFAULT now(),
    updated_by integer,
    updated_at timestamp without time zone DEFAULT now(),
    contact_person character varying(255)
);


--
-- Name: accounting_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.accounting_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: accounting_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.accounting_id_seq OWNED BY public.accounting.id;


--
-- Name: adhesives_glue; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.adhesives_glue (
    id integer NOT NULL,
    material_name character varying,
    material_type character varying,
    supplier_name character varying,
    quantity integer,
    weight double precision,
    received_at timestamp without time zone DEFAULT now(),
    supplier_id integer,
    supplier_currency_account_id integer,
    po_id integer
);


--
-- Name: adhesives_glue_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.adhesives_glue_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: adhesives_glue_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.adhesives_glue_id_seq OWNED BY public.adhesives_glue.id;


--
-- Name: alembic_version; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.alembic_version (
    version_num character varying(32) NOT NULL
);


--
-- Name: american_box; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.american_box (
    id integer NOT NULL,
    carton_length double precision,
    carton_width double precision,
    carton_height double precision,
    tounge_dimension double precision,
    glue_type character varying(100),
    design character varying(255),
    polygon_type character varying(100),
    notes text,
    sheet_length double precision,
    sheet_width double precision,
    flap_dimension double precision,
    piece_weight double precision,
    total_weight double precision,
    total_length double precision,
    rolls_weight double precision,
    waste_weight double precision,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    polygon_category character varying,
    client_id integer,
    cost double precision,
    currency character varying,
    gsm double precision,
    form_id integer,
    item_name character varying(255),
    expected_weight double precision,
    ton_price double precision,
    accounting_currency_account_id integer
);


--
-- Name: american_box_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.american_box_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: american_box_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.american_box_id_seq OWNED BY public.american_box.id;


--
-- Name: chemicals; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.chemicals (
    id integer NOT NULL,
    material_name character varying,
    material_type character varying,
    weight double precision,
    quantity integer,
    supplier_name character varying,
    received_at timestamp without time zone DEFAULT now(),
    supplier_id integer,
    supplier_currency_account_id integer,
    po_id integer
);


--
-- Name: chemicals_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.chemicals_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: chemicals_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.chemicals_id_seq OWNED BY public.chemicals.id;


--
-- Name: client_account; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.client_account (
    id integer NOT NULL,
    name character varying(255),
    email character varying(255),
    contact character varying(50),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- Name: client_account_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.client_account_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: client_account_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.client_account_id_seq OWNED BY public.client_account.id;


--
-- Name: client_job_orders; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.client_job_orders (
    id integer NOT NULL,
    client_id integer,
    job_order_id integer,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- Name: client_job_orders_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.client_job_orders_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: client_job_orders_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.client_job_orders_id_seq OWNED BY public.client_job_orders.id;


--
-- Name: component; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.component (
    id integer NOT NULL,
    material_name character varying(100),
    material_type character varying(100),
    color character varying(100),
    dimensions character varying(100),
    color_code character varying(100),
    sku_code character varying(100)
);


--
-- Name: component_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.component_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: component_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.component_id_seq OWNED BY public.component.id;


--
-- Name: component_invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.component_invoice (
    id integer NOT NULL,
    invoice_number text,
    supplier_id integer,
    component_purchase_order_id integer,
    component_id integer,
    amount double precision NOT NULL,
    currency character varying(10),
    status character varying(50),
    created_at timestamp with time zone DEFAULT now(),
    supp_currency_account_id integer,
    outstanding_balance double precision
);


--
-- Name: component_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.component_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: component_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.component_invoice_id_seq OWNED BY public.component_invoice.id;


--
-- Name: component_payment; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.component_payment (
    id integer NOT NULL,
    component_invoice_id integer,
    supplier_id integer,
    supp_currency_account_id integer,
    amount double precision NOT NULL,
    created_at timestamp with time zone DEFAULT now(),
    currency character varying(10)
);


--
-- Name: component_payment_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.component_payment_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: component_payment_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.component_payment_id_seq OWNED BY public.component_payment.id;


--
-- Name: component_price_history; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.component_price_history (
    id integer NOT NULL,
    supplier_component_id integer,
    unit character varying(100),
    price double precision,
    currency character varying(20),
    changed_by integer,
    changed_at timestamp with time zone,
    reason text
);


--
-- Name: component_price_history_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.component_price_history_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: component_price_history_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.component_price_history_id_seq OWNED BY public.component_price_history.id;


--
-- Name: component_purchase_order; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.component_purchase_order (
    id integer NOT NULL,
    po_number text,
    supp_currency_account_id integer,
    supplier_id integer,
    status text,
    total_amount double precision,
    currency character varying(10),
    supplier_component_id integer,
    created_by integer,
    component_id integer,
    description text,
    unit character varying(50),
    quantity double precision,
    weight_in_tons double precision,
    expected_delivery_date date,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


--
-- Name: component_purchase_order_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.component_purchase_order_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: component_purchase_order_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.component_purchase_order_id_seq OWNED BY public.component_purchase_order.id;


--
-- Name: currency_account; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.currency_account (
    id integer NOT NULL,
    currency character varying(50),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    accounting_id integer,
    client_id integer,
    outstanding_balance double precision,
    amount_paid double precision
);


--
-- Name: customer_currency_account_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.customer_currency_account_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: customer_currency_account_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.customer_currency_account_id_seq OWNED BY public.currency_account.id;


--
-- Name: department; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.department (
    id integer NOT NULL,
    name character varying NOT NULL,
    no_of_managers integer DEFAULT 0
);


--
-- Name: department_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.department_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: department_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.department_id_seq OWNED BY public.department.id;


--
-- Name: employee; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.employee (
    id integer NOT NULL,
    name character varying NOT NULL,
    email character varying NOT NULL,
    password character varying NOT NULL,
    role character varying NOT NULL
);


--
-- Name: employee_department; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.employee_department (
    id integer NOT NULL,
    employee_id integer,
    department_id integer
);


--
-- Name: employee_department_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.employee_department_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: employee_department_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.employee_department_id_seq OWNED BY public.employee_department.id;


--
-- Name: employee_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.employee_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: employee_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.employee_id_seq OWNED BY public.employee.id;


--
-- Name: final_item_invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.final_item_invoice (
    id integer NOT NULL,
    total_amount double precision NOT NULL,
    tax_percentage double precision,
    discount_percentage double precision,
    currency_account_id integer,
    client_id integer,
    unit_price double precision NOT NULL,
    final_quantity integer NOT NULL,
    item_serial_number text,
    status character varying,
    invoice_number character varying,
    created_at timestamp with time zone DEFAULT now(),
    amount_paid double precision,
    job_order_american_box_id integer,
    job_order_sheet_carton_id integer,
    job_order_rolls_id integer,
    item_name character varying,
    user_id integer,
    additional_attributes json
);


--
-- Name: final_item_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.final_item_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: final_item_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.final_item_invoice_id_seq OWNED BY public.final_item_invoice.id;


--
-- Name: flut; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.flut (
    id integer NOT NULL,
    layer_number integer NOT NULL,
    paper_type character varying(100) NOT NULL,
    supplier character varying(255),
    weight double precision,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    american_box_id integer,
    sheet_carton_id integer,
    roll_id integer,
    calculated_weight double precision
);


--
-- Name: flut_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.flut_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: flut_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.flut_id_seq OWNED BY public.flut.id;


--
-- Name: flut_roll_paper_associations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.flut_roll_paper_associations (
    id integer NOT NULL,
    paper_roll_id integer,
    allocated_weight double precision DEFAULT 0,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    serial_number character varying(255),
    user_id integer,
    weight_for_return double precision,
    layer_number integer NOT NULL,
    job_order_id integer,
    flute_id integer,
    waste_weight double precision,
    job_order_layer_id integer,
    trim_cm integer,
    trim_waste integer
);


--
-- Name: flut_roll_paper_associations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.flut_roll_paper_associations_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: flut_roll_paper_associations_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.flut_roll_paper_associations_id_seq OWNED BY public.flut_roll_paper_associations.id;


--
-- Name: form; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.form (
    id integer NOT NULL,
    form_number character varying,
    form_design character varying,
    design_file character varying,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: form_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.form_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: form_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.form_id_seq OWNED BY public.form.id;


--
-- Name: goods_received_notes; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.goods_received_notes (
    id bigint NOT NULL,
    grn_number text,
    purchase_order_id bigint,
    product_id bigint,
    notes text,
    status text DEFAULT 'Received'::text,
    supplier_weight_tons numeric(18,6),
    received_weight_tons numeric(18,6),
    batch_no bigint,
    received_by bigint,
    received_at timestamp with time zone DEFAULT now()
);


--
-- Name: goods_received_notes_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.goods_received_notes_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: goods_received_notes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.goods_received_notes_id_seq OWNED BY public.goods_received_notes.id;


--
-- Name: gsm; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.gsm (
    id integer NOT NULL,
    value double precision NOT NULL
);


--
-- Name: gsm_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.gsm_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: gsm_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.gsm_id_seq OWNED BY public.gsm.id;


--
-- Name: inks_and_solvents; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.inks_and_solvents (
    id integer NOT NULL,
    material_name character varying,
    material_type character varying,
    weight double precision,
    quantity integer,
    color character varying,
    supplier_name character varying,
    color_code character varying,
    received_at timestamp without time zone DEFAULT now(),
    supplier_id integer,
    supplier_currency_account_id integer,
    po_id integer
);


--
-- Name: inks_and_solvents_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.inks_and_solvents_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: inks_and_solvents_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.inks_and_solvents_id_seq OWNED BY public.inks_and_solvents.id;


--
-- Name: invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.invoice (
    id bigint NOT NULL,
    invoice_number text,
    supplier_id bigint,
    purchase_order_id bigint,
    amount numeric(18,6) NOT NULL,
    currency character varying(10),
    status character varying(50),
    created_at timestamp without time zone DEFAULT now(),
    supp_currency_account_id integer,
    outstanding_balance numeric(18,6) NOT NULL,
    invoice_date date
);


--
-- Name: invoice_file; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.invoice_file (
    id integer NOT NULL,
    invoice_id integer NOT NULL,
    file_path character varying,
    uploaded_at timestamp without time zone NOT NULL
);


--
-- Name: invoice_file_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.invoice_file_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: invoice_file_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.invoice_file_id_seq OWNED BY public.invoice_file.id;


--
-- Name: invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.invoice_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.invoice_id_seq OWNED BY public.invoice.id;


--
-- Name: item_invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.item_invoice (
    id integer NOT NULL,
    invoice_number character varying(100) NOT NULL,
    job_order_american_box_id integer,
    job_order_sheet_carton_id integer,
    job_order_rolls_id integer,
    payment_type integer,
    payment_terms text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    notes text,
    total_price double precision,
    currency_account_id integer,
    CONSTRAINT chk_one_junction CHECK ((((((job_order_american_box_id IS NOT NULL))::integer + ((job_order_sheet_carton_id IS NOT NULL))::integer) + ((job_order_rolls_id IS NOT NULL))::integer) = 1))
);


--
-- Name: item_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.item_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: item_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.item_invoice_id_seq OWNED BY public.item_invoice.id;


--
-- Name: job_order_american_box; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_american_box (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    american_box_id integer NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    quantity integer,
    number_of_outs integer,
    status character varying,
    serial_number character varying,
    stored_at timestamp without time zone,
    shipped_at timestamp without time zone,
    produced_weight double precision,
    total_waste double precision,
    stored_quantity double precision,
    unit_price double precision
);


--
-- Name: job_order_american_box_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_american_box_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_american_box_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_american_box_id_seq OWNED BY public.job_order_american_box.id;


--
-- Name: job_order_analytics; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_analytics (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    total_production_weight double precision,
    total_waste double precision,
    trim_waste double precision,
    actual_waste double precision,
    actual_meter_length double precision,
    created_at timestamp without time zone,
    updated_at timestamp without time zone
);


--
-- Name: job_order_analytics_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_analytics_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_analytics_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_analytics_id_seq OWNED BY public.job_order_analytics.id;


--
-- Name: job_order_flut_rolls; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_flut_rolls (
    id integer NOT NULL,
    flut_id integer,
    paper_roll_id integer,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    american_box_id integer,
    sheet_carton_id integer,
    roll_id integer,
    job_order_id integer,
    layer_number integer NOT NULL
);


--
-- Name: job_order_flut_rolls_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_flut_rolls_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_flut_rolls_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_flut_rolls_id_seq OWNED BY public.job_order_flut_rolls.id;


--
-- Name: job_order_layers; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_layers (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    layer_number integer NOT NULL,
    allocated_width double precision,
    trim_waste double precision,
    calculated_weight double precision,
    remaining_weight double precision,
    paper_type character varying(100) NOT NULL,
    "GSM" double precision,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    updated_at timestamp with time zone DEFAULT now() NOT NULL
);


--
-- Name: job_order_layers_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_layers_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_layers_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_layers_id_seq OWNED BY public.job_order_layers.id;


--
-- Name: job_order_portal; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_portal (
    id integer NOT NULL,
    job_order_id integer,
    order_portal_id integer,
    created_at timestamp without time zone DEFAULT now()
);


--
-- Name: job_order_portal_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_portal_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_portal_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_portal_id_seq OWNED BY public.job_order_portal.id;


--
-- Name: job_order_rolls; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_rolls (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    roll_id integer NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    quantity integer,
    status character varying,
    serial_number character varying,
    stored_at timestamp without time zone,
    shipped_at timestamp without time zone,
    produced_weight double precision,
    total_waste double precision,
    stored_quantity double precision,
    unit_price double precision
);


--
-- Name: job_order_rolls_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_rolls_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_rolls_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_rolls_id_seq OWNED BY public.job_order_rolls.id;


--
-- Name: job_order_sheet_carton; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_sheet_carton (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    sheet_carton_id integer NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    quantity integer,
    number_of_outs integer,
    status character varying,
    serial_number character varying,
    stored_at timestamp without time zone,
    shipped_at timestamp without time zone,
    produced_weight double precision,
    total_waste double precision,
    stored_quantity double precision,
    unit_price double precision
);


--
-- Name: job_order_sheet_carton_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_sheet_carton_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_sheet_carton_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_sheet_carton_id_seq OWNED BY public.job_order_sheet_carton.id;


--
-- Name: job_order_steps; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_order_steps (
    id integer NOT NULL,
    job_order_id integer NOT NULL,
    step character varying NOT NULL,
    status character varying,
    start_time timestamp without time zone,
    stop_time timestamp without time zone,
    reactivate_time timestamp without time zone,
    stop_reason character varying,
    production_quantity integer DEFAULT 0 NOT NULL,
    waste_quantity integer DEFAULT 0 NOT NULL,
    created_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT job_order_steps_production_quantity_check CHECK ((production_quantity >= 0)),
    CONSTRAINT job_order_steps_waste_quantity_check CHECK ((waste_quantity >= 0))
);


--
-- Name: job_order_steps_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_order_steps_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_order_steps_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_order_steps_id_seq OWNED BY public.job_order_steps.id;


--
-- Name: job_orders; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.job_orders (
    id integer NOT NULL,
    working_width double precision NOT NULL,
    calculated_weight double precision,
    order_type character varying NOT NULL,
    meter_length double precision,
    roll_width double precision,
    status character varying(50),
    started_at timestamp without time zone,
    ended_at timestamp without time zone,
    progress character varying,
    created_at timestamp without time zone DEFAULT now(),
    total_produced_weight double precision,
    total_waste_weight double precision,
    total_trim_waste double precision
);


--
-- Name: job_orders_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.job_orders_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: job_orders_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.job_orders_id_seq OWNED BY public.job_orders.id;


--
-- Name: order_portal; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.order_portal (
    id integer NOT NULL,
    client_id integer,
    item character varying(100),
    american_box_id integer,
    sheet_carton_id integer,
    rolls_id integer,
    quantity integer,
    notes text,
    status character varying(50) DEFAULT 'pending'::character varying,
    created_at timestamp without time zone DEFAULT now(),
    started_at timestamp without time zone,
    job_order_id integer,
    CONSTRAINT order_portal_quantity_check CHECK ((quantity >= 0))
);


--
-- Name: order_portal_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.order_portal_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: order_portal_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.order_portal_id_seq OWNED BY public.order_portal.id;


--
-- Name: order_steps; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.order_steps (
    id integer NOT NULL,
    step_name character varying NOT NULL,
    description character varying,
    step_order integer NOT NULL,
    status character varying,
    american_box_id integer,
    sheet_carton_id integer,
    roll_id integer
);


--
-- Name: order_steps_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.order_steps_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: order_steps_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.order_steps_id_seq OWNED BY public.order_steps.id;


--
-- Name: packaging; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.packaging (
    id integer NOT NULL,
    material_name character varying,
    material_type character varying,
    weight double precision,
    quantity integer,
    dimensions double precision,
    supplier_name character varying,
    received_at timestamp without time zone DEFAULT now(),
    supplier_id integer,
    supplier_currency_account_id integer,
    po_id integer
);


--
-- Name: packaging_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.packaging_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: packaging_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.packaging_id_seq OWNED BY public.packaging.id;


--
-- Name: packing_list; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.packing_list (
    id integer NOT NULL,
    name character varying(255),
    description text,
    number_of_orders integer,
    created_at timestamp without time zone DEFAULT now()
);


--
-- Name: packing_list_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.packing_list_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: packing_list_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.packing_list_id_seq OWNED BY public.packing_list.id;


--
-- Name: packing_list_invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.packing_list_invoice (
    id integer NOT NULL,
    packing_list_id integer NOT NULL,
    batch_serial character varying(255) NOT NULL,
    job_order_item_id integer,
    item_name character varying(255),
    type character varying(50),
    unit_cost double precision,
    quantity double precision,
    total double precision,
    currency character varying(10),
    client_name character varying(255),
    client_email character varying(255),
    client_phone character varying(50),
    created_at timestamp without time zone DEFAULT now()
);


--
-- Name: packing_list_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.packing_list_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: packing_list_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.packing_list_invoice_id_seq OWNED BY public.packing_list_invoice.id;


--
-- Name: packing_list_item; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.packing_list_item (
    id integer NOT NULL,
    packing_list_id integer,
    item_serial character varying(255),
    job_order_item_id integer,
    item_id integer,
    type character varying(50)
);


--
-- Name: packing_list_item_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.packing_list_item_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: packing_list_item_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.packing_list_item_id_seq OWNED BY public.packing_list_item.id;


--
-- Name: paper_rolls; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.paper_rolls (
    id integer NOT NULL,
    raw_id integer,
    roll_id integer NOT NULL,
    paper_type character varying NOT NULL,
    gsm double precision NOT NULL,
    roll_width double precision NOT NULL,
    job_order_id integer,
    serial_number character varying NOT NULL,
    status character varying DEFAULT 'available'::character varying NOT NULL,
    degree character varying,
    weight double precision,
    cost double precision,
    currency character varying,
    summary_id integer,
    category character varying(100),
    po_id integer
);


--
-- Name: paper_rolls_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.paper_rolls_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: paper_rolls_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.paper_rolls_id_seq OWNED BY public.paper_rolls.id;


--
-- Name: paper_type; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.paper_type (
    id integer NOT NULL,
    type character varying(100) NOT NULL
);


--
-- Name: paper_type_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.paper_type_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: paper_type_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.paper_type_id_seq OWNED BY public.paper_type.id;


--
-- Name: payment; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.payment (
    id bigint NOT NULL,
    invoice_id bigint,
    supplier_currency_account_id bigint,
    amount numeric(18,6) NOT NULL,
    created_at timestamp without time zone DEFAULT now(),
    additional_fields json,
    payment_method_id bigint,
    payment_method character varying
);


--
-- Name: payment_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.payment_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: payment_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.payment_id_seq OWNED BY public.payment.id;


--
-- Name: payment_method_attributes; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.payment_method_attributes (
    id integer NOT NULL,
    payment_method_id integer,
    method_attributes jsonb,
    created_at timestamp without time zone DEFAULT now() NOT NULL
);


--
-- Name: payment_method_attributes_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.payment_method_attributes_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: payment_method_attributes_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.payment_method_attributes_id_seq OWNED BY public.payment_method_attributes.id;


--
-- Name: payment_methods; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.payment_methods (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    description text,
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    attributes json,
    type character varying(255)
);


--
-- Name: payment_methods_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.payment_methods_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: payment_methods_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.payment_methods_id_seq OWNED BY public.payment_methods.id;


--
-- Name: payments; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.payments (
    id integer NOT NULL,
    invoice_id integer,
    payment_amount double precision NOT NULL,
    payment_method_id integer,
    payment_date timestamp with time zone DEFAULT CURRENT_TIMESTAMP,
    notes text,
    currency_account_id integer,
    additional_feilds json,
    payment_method character varying
);


--
-- Name: payments_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.payments_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: payments_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.payments_id_seq OWNED BY public.payments.id;


--
-- Name: performa_invoice; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.performa_invoice (
    id integer NOT NULL,
    item_name character varying(255) NOT NULL,
    item_type character varying(255),
    quantity integer,
    weight double precision,
    payment_type integer,
    paymet_terms character varying(255),
    notes text,
    unit_price double precision,
    total_price double precision,
    currency_account_id integer,
    status character varying(100),
    additional_attributes json,
    accounting_id integer,
    invoice_code character varying
);


--
-- Name: performa_invoice_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.performa_invoice_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: performa_invoice_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.performa_invoice_id_seq OWNED BY public.performa_invoice.id;


--
-- Name: product; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.product (
    id bigint NOT NULL,
    sku_code text NOT NULL,
    material_type text NOT NULL,
    degree text NOT NULL,
    gsm integer,
    roll_width_cm integer,
    base_unit text DEFAULT 'TON'::text,
    created_at timestamp with time zone DEFAULT now(),
    category text
);


--
-- Name: product_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.product_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: product_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.product_id_seq OWNED BY public.product.id;


--
-- Name: production_component; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.production_component (
    id integer NOT NULL,
    component character varying,
    material_name character varying,
    material_type character varying,
    quantity integer,
    weight double precision,
    color character varying,
    color_code character varying,
    updated_at timestamp without time zone,
    dimensions double precision DEFAULT 0.0
);


--
-- Name: production_component_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.production_component ALTER COLUMN id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.production_component_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: production_line; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.production_line (
    id integer NOT NULL,
    step_id integer NOT NULL,
    job_order_id integer NOT NULL,
    status character varying(50) DEFAULT 'pending'::character varying NOT NULL,
    weight double precision,
    quantity integer,
    created_at timestamp without time zone DEFAULT now() NOT NULL,
    eta interval,
    sheet_weight double precision,
    production_weight double precision,
    actual_meter_length double precision,
    waste double precision,
    length double precision,
    width double precision
);


--
-- Name: production_line_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.production_line_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: production_line_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.production_line_id_seq OWNED BY public.production_line.id;


--
-- Name: purchase_order; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.purchase_order (
    id bigint NOT NULL,
    po_number text,
    supplier_currency_account_id bigint,
    supplier_id bigint,
    status text,
    total_amount numeric(18,6) DEFAULT 0,
    currency character varying(10),
    created_by bigint,
    supplier_product_id bigint,
    product_id bigint,
    description text,
    unit text,
    quantity numeric(18,6) NOT NULL,
    weight_in_tons numeric(18,6) NOT NULL,
    expected_delivery_date date,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now()
);


--
-- Name: purchase_order_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.purchase_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: purchase_order_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.purchase_order_id_seq OWNED BY public.purchase_order.id;


--
-- Name: qc; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.qc (
    id integer NOT NULL,
    bct text,
    weight double precision,
    status character varying(100),
    created_at timestamp without time zone,
    american_box_job_order_id integer,
    sheet_carton_job_order_id integer,
    rolls_job_order_id integer,
    item_id integer,
    job_order_id integer,
    CONSTRAINT only_one_item_type CHECK ((((((american_box_job_order_id IS NOT NULL))::integer + ((sheet_carton_job_order_id IS NOT NULL))::integer) + ((rolls_job_order_id IS NOT NULL))::integer) = 1))
);


--
-- Name: qc_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.qc_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: qc_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.qc_id_seq OWNED BY public.qc.id;


--
-- Name: raw_material; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.raw_material (
    id integer NOT NULL,
    category character varying,
    supplier_name character varying,
    degree character varying NOT NULL,
    quantity integer NOT NULL,
    paper_type character varying NOT NULL,
    roll_width double precision NOT NULL,
    gsm double precision NOT NULL,
    received_at timestamp without time zone,
    job_order_id integer NOT NULL,
    serial_number character varying,
    status character varying,
    weight double precision,
    summary_id integer,
    supp_currency_account_id integer,
    supplier_id integer,
    po_id integer
);


--
-- Name: raw_material_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.raw_material_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: raw_material_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.raw_material_id_seq OWNED BY public.raw_material.id;


--
-- Name: raw_materials_summary; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.raw_materials_summary (
    id integer NOT NULL,
    category character varying NOT NULL,
    supplier_name character varying,
    degree character varying NOT NULL,
    quantity integer NOT NULL,
    paper_type character varying NOT NULL,
    roll_width double precision NOT NULL,
    gsm double precision NOT NULL,
    weight double precision,
    supp_id integer NOT NULL,
    created_at timestamp without time zone
);


--
-- Name: raw_materials_summary_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.raw_materials_summary_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: raw_materials_summary_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.raw_materials_summary_id_seq OWNED BY public.raw_materials_summary.id;


--
-- Name: rolls; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.rolls (
    id integer NOT NULL,
    roll_width double precision,
    design character varying(255),
    notes text,
    polygon_type character varying(100),
    total_weight double precision,
    waste_weight double precision,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    polygon_category character varying,
    client_id integer,
    cost double precision,
    currency character varying,
    gsm double precision,
    form_id integer,
    item_name character varying(255),
    expected_weight double precision,
    ton_price double precision,
    accounting_currency_account_id integer
);


--
-- Name: rolls_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.rolls_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: rolls_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.rolls_id_seq OWNED BY public.rolls.id;


--
-- Name: router_access; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.router_access (
    id integer NOT NULL,
    department_id integer,
    resource_name character varying NOT NULL
);


--
-- Name: router_access_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.router_access_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: router_access_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.router_access_id_seq OWNED BY public.router_access.id;


--
-- Name: sheet_carton; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.sheet_carton (
    id integer NOT NULL,
    polygon_type character varying(100),
    design character varying(255),
    notes text,
    sheet_length double precision,
    sheet_width double precision,
    total_weight double precision,
    rolls_weight double precision,
    waste_weight double precision,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP,
    polygon_category character varying,
    client_id integer,
    cost double precision,
    currency character varying,
    gsm double precision,
    form_id integer,
    item_name character varying(255),
    expected_weight double precision,
    ton_price double precision,
    accounting_currency_account_id integer
);


--
-- Name: sheet_carton_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.sheet_carton_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: sheet_carton_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.sheet_carton_id_seq OWNED BY public.sheet_carton.id;


--
-- Name: stitching_material; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.stitching_material (
    id integer NOT NULL,
    material_name character varying,
    material_type character varying,
    weight double precision,
    quantity integer,
    supplier_name character varying,
    received_at timestamp without time zone DEFAULT now(),
    supplier_id integer,
    supplier_currency_account_id integer,
    po_id integer
);


--
-- Name: stitching_material_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.stitching_material_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: stitching_material_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.stitching_material_id_seq OWNED BY public.stitching_material.id;


--
-- Name: storage; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.storage (
    id integer NOT NULL,
    weight double precision,
    quantity integer,
    job_order_american_box_id integer,
    job_order_sheet_carton_id integer,
    job_order_rolls_id integer,
    created_at timestamp without time zone,
    item_serial character varying(255)
);


--
-- Name: storage_batch; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.storage_batch (
    id integer NOT NULL,
    quantity integer,
    batch_serial character varying,
    item_type character varying NOT NULL,
    storage_id integer NOT NULL,
    pallet_index integer,
    status character varying,
    created_at timestamp without time zone,
    carton_length double precision,
    carton_width double precision,
    carton_height double precision,
    client_name character varying,
    unit_price double precision,
    sheet_length double precision,
    item_name character varying
);


--
-- Name: storage_batch_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.storage_batch_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: storage_batch_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.storage_batch_id_seq OWNED BY public.storage_batch.id;


--
-- Name: storage_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.storage_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: storage_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.storage_id_seq OWNED BY public.storage.id;


--
-- Name: supplier; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.supplier (
    id bigint NOT NULL,
    code text,
    supplier_name text,
    contact_name text,
    contact_email text,
    phone text,
    address text,
    tax_id text,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now(),
    type text
);


--
-- Name: supplier_component; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.supplier_component (
    id integer NOT NULL,
    supplier_id integer,
    supp_currency_account_id integer,
    component_id integer,
    currency character varying(100),
    supplier_sku_code text,
    price double precision,
    unit character varying(100),
    last_price_updated_by integer,
    last_price_updated_at timestamp with time zone DEFAULT now()
);


--
-- Name: supplier_component_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.supplier_component_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: supplier_component_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.supplier_component_id_seq OWNED BY public.supplier_component.id;


--
-- Name: supplier_currency_account; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.supplier_currency_account (
    id bigint NOT NULL,
    supplier_id bigint NOT NULL,
    currency character(50) NOT NULL,
    account_ref text,
    created_at timestamp with time zone DEFAULT now(),
    updated_at timestamp with time zone DEFAULT now(),
    total_outstanding_balance double precision DEFAULT 0 NOT NULL,
    total_invoice_amount double precision DEFAULT 0 NOT NULL,
    total_amount_paid double precision DEFAULT 0 NOT NULL
);


--
-- Name: supplier_currency_account_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.supplier_currency_account_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: supplier_currency_account_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.supplier_currency_account_id_seq OWNED BY public.supplier_currency_account.id;


--
-- Name: supplier_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.supplier_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: supplier_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.supplier_id_seq OWNED BY public.supplier.id;


--
-- Name: supplier_product; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.supplier_product (
    id bigint NOT NULL,
    supplier_currency_account_id bigint,
    product_id bigint,
    supplier_sku_code text,
    ton_price numeric(18,6) NOT NULL,
    price_currency character(50) NOT NULL,
    last_price_updated_by bigint,
    last_price_updated_at timestamp with time zone DEFAULT now(),
    supplier_id bigint
);


--
-- Name: supplier_product_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.supplier_product_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: supplier_product_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.supplier_product_id_seq OWNED BY public.supplier_product.id;


--
-- Name: tape; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.tape (
    id integer NOT NULL,
    item character varying,
    size_raw character varying,
    width double precision,
    thickness character varying,
    length double precision,
    gross_weight double precision,
    roll_number character varying,
    made_in character varying,
    supplier_currency_account_id integer,
    supplier_id integer,
    quantity integer,
    po_id integer
);


--
-- Name: tape_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.tape_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: tape_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.tape_id_seq OWNED BY public.tape.id;


--
-- Name: tape_summary; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.tape_summary (
    id integer NOT NULL,
    item character varying,
    width double precision,
    thickness character varying,
    length double precision,
    total_quantity integer DEFAULT 0,
    total_gross_weight double precision DEFAULT 0
);


--
-- Name: tape_summary_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.tape_summary_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: tape_summary_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.tape_summary_id_seq OWNED BY public.tape_summary.id;


--
-- Name: ton_price_history; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.ton_price_history (
    id bigint NOT NULL,
    supplier_product_id bigint,
    ton_price numeric(18,6) NOT NULL,
    currency character(50) NOT NULL,
    changed_by bigint,
    reason text,
    changed_at timestamp with time zone DEFAULT now()
);


--
-- Name: ton_price_history_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.ton_price_history_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- Name: ton_price_history_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.ton_price_history_id_seq OWNED BY public.ton_price_history.id;


--
-- Name: accounting id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.accounting ALTER COLUMN id SET DEFAULT nextval('public.accounting_id_seq'::regclass);


--
-- Name: adhesives_glue id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adhesives_glue ALTER COLUMN id SET DEFAULT nextval('public.adhesives_glue_id_seq'::regclass);


--
-- Name: american_box id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.american_box ALTER COLUMN id SET DEFAULT nextval('public.american_box_id_seq'::regclass);


--
-- Name: chemicals id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chemicals ALTER COLUMN id SET DEFAULT nextval('public.chemicals_id_seq'::regclass);


--
-- Name: client_account id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_account ALTER COLUMN id SET DEFAULT nextval('public.client_account_id_seq'::regclass);


--
-- Name: client_job_orders id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_job_orders ALTER COLUMN id SET DEFAULT nextval('public.client_job_orders_id_seq'::regclass);


--
-- Name: component id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component ALTER COLUMN id SET DEFAULT nextval('public.component_id_seq'::regclass);


--
-- Name: component_invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice ALTER COLUMN id SET DEFAULT nextval('public.component_invoice_id_seq'::regclass);


--
-- Name: component_payment id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_payment ALTER COLUMN id SET DEFAULT nextval('public.component_payment_id_seq'::regclass);


--
-- Name: component_price_history id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_price_history ALTER COLUMN id SET DEFAULT nextval('public.component_price_history_id_seq'::regclass);


--
-- Name: component_purchase_order id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order ALTER COLUMN id SET DEFAULT nextval('public.component_purchase_order_id_seq'::regclass);


--
-- Name: currency_account id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.currency_account ALTER COLUMN id SET DEFAULT nextval('public.customer_currency_account_id_seq'::regclass);


--
-- Name: department id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.department ALTER COLUMN id SET DEFAULT nextval('public.department_id_seq'::regclass);


--
-- Name: employee id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee ALTER COLUMN id SET DEFAULT nextval('public.employee_id_seq'::regclass);


--
-- Name: employee_department id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee_department ALTER COLUMN id SET DEFAULT nextval('public.employee_department_id_seq'::regclass);


--
-- Name: final_item_invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice ALTER COLUMN id SET DEFAULT nextval('public.final_item_invoice_id_seq'::regclass);


--
-- Name: flut id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut ALTER COLUMN id SET DEFAULT nextval('public.flut_id_seq'::regclass);


--
-- Name: flut_roll_paper_associations id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations ALTER COLUMN id SET DEFAULT nextval('public.flut_roll_paper_associations_id_seq'::regclass);


--
-- Name: form id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.form ALTER COLUMN id SET DEFAULT nextval('public.form_id_seq'::regclass);


--
-- Name: goods_received_notes id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goods_received_notes ALTER COLUMN id SET DEFAULT nextval('public.goods_received_notes_id_seq'::regclass);


--
-- Name: gsm id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.gsm ALTER COLUMN id SET DEFAULT nextval('public.gsm_id_seq'::regclass);


--
-- Name: inks_and_solvents id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inks_and_solvents ALTER COLUMN id SET DEFAULT nextval('public.inks_and_solvents_id_seq'::regclass);


--
-- Name: invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice ALTER COLUMN id SET DEFAULT nextval('public.invoice_id_seq'::regclass);


--
-- Name: invoice_file id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice_file ALTER COLUMN id SET DEFAULT nextval('public.invoice_file_id_seq'::regclass);


--
-- Name: item_invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice ALTER COLUMN id SET DEFAULT nextval('public.item_invoice_id_seq'::regclass);


--
-- Name: job_order_american_box id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_american_box ALTER COLUMN id SET DEFAULT nextval('public.job_order_american_box_id_seq'::regclass);


--
-- Name: job_order_analytics id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_analytics ALTER COLUMN id SET DEFAULT nextval('public.job_order_analytics_id_seq'::regclass);


--
-- Name: job_order_flut_rolls id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls ALTER COLUMN id SET DEFAULT nextval('public.job_order_flut_rolls_id_seq'::regclass);


--
-- Name: job_order_layers id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_layers ALTER COLUMN id SET DEFAULT nextval('public.job_order_layers_id_seq'::regclass);


--
-- Name: job_order_portal id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_portal ALTER COLUMN id SET DEFAULT nextval('public.job_order_portal_id_seq'::regclass);


--
-- Name: job_order_rolls id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_rolls ALTER COLUMN id SET DEFAULT nextval('public.job_order_rolls_id_seq'::regclass);


--
-- Name: job_order_sheet_carton id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_sheet_carton ALTER COLUMN id SET DEFAULT nextval('public.job_order_sheet_carton_id_seq'::regclass);


--
-- Name: job_order_steps id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_steps ALTER COLUMN id SET DEFAULT nextval('public.job_order_steps_id_seq'::regclass);


--
-- Name: job_orders id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_orders ALTER COLUMN id SET DEFAULT nextval('public.job_orders_id_seq'::regclass);


--
-- Name: order_portal id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal ALTER COLUMN id SET DEFAULT nextval('public.order_portal_id_seq'::regclass);


--
-- Name: order_steps id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_steps ALTER COLUMN id SET DEFAULT nextval('public.order_steps_id_seq'::regclass);


--
-- Name: packaging id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packaging ALTER COLUMN id SET DEFAULT nextval('public.packaging_id_seq'::regclass);


--
-- Name: packing_list id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list ALTER COLUMN id SET DEFAULT nextval('public.packing_list_id_seq'::regclass);


--
-- Name: packing_list_invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_invoice ALTER COLUMN id SET DEFAULT nextval('public.packing_list_invoice_id_seq'::regclass);


--
-- Name: packing_list_item id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_item ALTER COLUMN id SET DEFAULT nextval('public.packing_list_item_id_seq'::regclass);


--
-- Name: paper_rolls id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls ALTER COLUMN id SET DEFAULT nextval('public.paper_rolls_id_seq'::regclass);


--
-- Name: paper_type id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_type ALTER COLUMN id SET DEFAULT nextval('public.paper_type_id_seq'::regclass);


--
-- Name: payment id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment ALTER COLUMN id SET DEFAULT nextval('public.payment_id_seq'::regclass);


--
-- Name: payment_method_attributes id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment_method_attributes ALTER COLUMN id SET DEFAULT nextval('public.payment_method_attributes_id_seq'::regclass);


--
-- Name: payment_methods id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment_methods ALTER COLUMN id SET DEFAULT nextval('public.payment_methods_id_seq'::regclass);


--
-- Name: payments id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payments ALTER COLUMN id SET DEFAULT nextval('public.payments_id_seq'::regclass);


--
-- Name: performa_invoice id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.performa_invoice ALTER COLUMN id SET DEFAULT nextval('public.performa_invoice_id_seq'::regclass);


--
-- Name: product id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.product ALTER COLUMN id SET DEFAULT nextval('public.product_id_seq'::regclass);


--
-- Name: production_line id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.production_line ALTER COLUMN id SET DEFAULT nextval('public.production_line_id_seq'::regclass);


--
-- Name: purchase_order id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order ALTER COLUMN id SET DEFAULT nextval('public.purchase_order_id_seq'::regclass);


--
-- Name: qc id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.qc ALTER COLUMN id SET DEFAULT nextval('public.qc_id_seq'::regclass);


--
-- Name: raw_material id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material ALTER COLUMN id SET DEFAULT nextval('public.raw_material_id_seq'::regclass);


--
-- Name: raw_materials_summary id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_materials_summary ALTER COLUMN id SET DEFAULT nextval('public.raw_materials_summary_id_seq'::regclass);


--
-- Name: rolls id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rolls ALTER COLUMN id SET DEFAULT nextval('public.rolls_id_seq'::regclass);


--
-- Name: router_access id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.router_access ALTER COLUMN id SET DEFAULT nextval('public.router_access_id_seq'::regclass);


--
-- Name: sheet_carton id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sheet_carton ALTER COLUMN id SET DEFAULT nextval('public.sheet_carton_id_seq'::regclass);


--
-- Name: stitching_material id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stitching_material ALTER COLUMN id SET DEFAULT nextval('public.stitching_material_id_seq'::regclass);


--
-- Name: storage id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage ALTER COLUMN id SET DEFAULT nextval('public.storage_id_seq'::regclass);


--
-- Name: storage_batch id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage_batch ALTER COLUMN id SET DEFAULT nextval('public.storage_batch_id_seq'::regclass);


--
-- Name: supplier id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier ALTER COLUMN id SET DEFAULT nextval('public.supplier_id_seq'::regclass);


--
-- Name: supplier_component id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component ALTER COLUMN id SET DEFAULT nextval('public.supplier_component_id_seq'::regclass);


--
-- Name: supplier_currency_account id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_currency_account ALTER COLUMN id SET DEFAULT nextval('public.supplier_currency_account_id_seq'::regclass);


--
-- Name: supplier_product id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product ALTER COLUMN id SET DEFAULT nextval('public.supplier_product_id_seq'::regclass);


--
-- Name: tape id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape ALTER COLUMN id SET DEFAULT nextval('public.tape_id_seq'::regclass);


--
-- Name: tape_summary id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape_summary ALTER COLUMN id SET DEFAULT nextval('public.tape_summary_id_seq'::regclass);


--
-- Name: ton_price_history id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ton_price_history ALTER COLUMN id SET DEFAULT nextval('public.ton_price_history_id_seq'::regclass);


--
-- Name: accounting accounting_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.accounting
    ADD CONSTRAINT accounting_pkey PRIMARY KEY (id);


--
-- Name: adhesives_glue adhesives_glue_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adhesives_glue
    ADD CONSTRAINT adhesives_glue_pkey PRIMARY KEY (id);


--
-- Name: alembic_version alembic_version_pkc; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.alembic_version
    ADD CONSTRAINT alembic_version_pkc PRIMARY KEY (version_num);


--
-- Name: american_box american_box_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.american_box
    ADD CONSTRAINT american_box_pkey PRIMARY KEY (id);


--
-- Name: chemicals chemicals_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chemicals
    ADD CONSTRAINT chemicals_pkey PRIMARY KEY (id);


--
-- Name: client_account client_account_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_account
    ADD CONSTRAINT client_account_pkey PRIMARY KEY (id);


--
-- Name: client_job_orders client_job_orders_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_job_orders
    ADD CONSTRAINT client_job_orders_pkey PRIMARY KEY (id);


--
-- Name: component_invoice component_invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice
    ADD CONSTRAINT component_invoice_pkey PRIMARY KEY (id);


--
-- Name: component_payment component_payment_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_payment
    ADD CONSTRAINT component_payment_pkey PRIMARY KEY (id);


--
-- Name: component component_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component
    ADD CONSTRAINT component_pkey PRIMARY KEY (id);


--
-- Name: component_price_history component_price_history_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_price_history
    ADD CONSTRAINT component_price_history_pkey PRIMARY KEY (id);


--
-- Name: component_purchase_order component_purchase_order_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_pkey PRIMARY KEY (id);


--
-- Name: currency_account customer_currency_account_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.currency_account
    ADD CONSTRAINT customer_currency_account_pkey PRIMARY KEY (id);


--
-- Name: department department_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.department
    ADD CONSTRAINT department_name_key UNIQUE (name);


--
-- Name: department department_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.department
    ADD CONSTRAINT department_pkey PRIMARY KEY (id);


--
-- Name: employee_department employee_department_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee_department
    ADD CONSTRAINT employee_department_pkey PRIMARY KEY (id);


--
-- Name: employee employee_email_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee
    ADD CONSTRAINT employee_email_key UNIQUE (email);


--
-- Name: employee employee_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee
    ADD CONSTRAINT employee_pkey PRIMARY KEY (id);


--
-- Name: final_item_invoice final_item_invoice_invoice_number_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_invoice_number_key UNIQUE (invoice_number);


--
-- Name: final_item_invoice final_item_invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_pkey PRIMARY KEY (id);


--
-- Name: flut flut_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut
    ADD CONSTRAINT flut_pkey PRIMARY KEY (id);


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_pkey PRIMARY KEY (id);


--
-- Name: form form_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.form
    ADD CONSTRAINT form_pkey PRIMARY KEY (id);


--
-- Name: goods_received_notes goods_received_notes_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goods_received_notes
    ADD CONSTRAINT goods_received_notes_pkey PRIMARY KEY (id);


--
-- Name: gsm gsm_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.gsm
    ADD CONSTRAINT gsm_pkey PRIMARY KEY (id);


--
-- Name: gsm gsm_value_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.gsm
    ADD CONSTRAINT gsm_value_key UNIQUE (value);


--
-- Name: inks_and_solvents inks_and_solvents_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inks_and_solvents
    ADD CONSTRAINT inks_and_solvents_pkey PRIMARY KEY (id);


--
-- Name: invoice_file invoice_file_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice_file
    ADD CONSTRAINT invoice_file_pkey PRIMARY KEY (id);


--
-- Name: invoice invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_pkey PRIMARY KEY (id);


--
-- Name: item_invoice item_invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT item_invoice_pkey PRIMARY KEY (id);


--
-- Name: job_order_american_box job_order_american_box_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_american_box
    ADD CONSTRAINT job_order_american_box_pkey PRIMARY KEY (id);


--
-- Name: job_order_analytics job_order_analytics_job_order_id_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_analytics
    ADD CONSTRAINT job_order_analytics_job_order_id_key UNIQUE (job_order_id);


--
-- Name: job_order_analytics job_order_analytics_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_analytics
    ADD CONSTRAINT job_order_analytics_pkey PRIMARY KEY (id);


--
-- Name: job_order_flut_rolls job_order_flut_rolls_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_pkey PRIMARY KEY (id);


--
-- Name: job_order_layers job_order_layers_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_layers
    ADD CONSTRAINT job_order_layers_pkey PRIMARY KEY (id);


--
-- Name: job_order_portal job_order_portal_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_portal
    ADD CONSTRAINT job_order_portal_pkey PRIMARY KEY (id);


--
-- Name: job_order_rolls job_order_rolls_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_rolls
    ADD CONSTRAINT job_order_rolls_pkey PRIMARY KEY (id);


--
-- Name: job_order_sheet_carton job_order_sheet_carton_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_sheet_carton
    ADD CONSTRAINT job_order_sheet_carton_pkey PRIMARY KEY (id);


--
-- Name: job_order_steps job_order_steps_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_steps
    ADD CONSTRAINT job_order_steps_pkey PRIMARY KEY (id);


--
-- Name: job_orders job_orders_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_orders
    ADD CONSTRAINT job_orders_pkey PRIMARY KEY (id);


--
-- Name: order_portal order_portal_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_pkey PRIMARY KEY (id);


--
-- Name: order_steps order_steps_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_steps
    ADD CONSTRAINT order_steps_pkey PRIMARY KEY (id);


--
-- Name: packaging packaging_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packaging
    ADD CONSTRAINT packaging_pkey PRIMARY KEY (id);


--
-- Name: packing_list_invoice packing_list_invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_invoice
    ADD CONSTRAINT packing_list_invoice_pkey PRIMARY KEY (id);


--
-- Name: packing_list_item packing_list_item_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_item
    ADD CONSTRAINT packing_list_item_pkey PRIMARY KEY (id);


--
-- Name: packing_list packing_list_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list
    ADD CONSTRAINT packing_list_pkey PRIMARY KEY (id);


--
-- Name: paper_rolls paper_rolls_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls
    ADD CONSTRAINT paper_rolls_pkey PRIMARY KEY (id);


--
-- Name: paper_rolls paper_rolls_serial_number_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls
    ADD CONSTRAINT paper_rolls_serial_number_key UNIQUE (serial_number);


--
-- Name: paper_type paper_type_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_type
    ADD CONSTRAINT paper_type_pkey PRIMARY KEY (id);


--
-- Name: paper_type paper_type_type_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_type
    ADD CONSTRAINT paper_type_type_key UNIQUE (type);


--
-- Name: payment_method_attributes payment_method_attributes_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment_method_attributes
    ADD CONSTRAINT payment_method_attributes_pkey PRIMARY KEY (id);


--
-- Name: payment_methods payment_methods_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment_methods
    ADD CONSTRAINT payment_methods_pkey PRIMARY KEY (id);


--
-- Name: payment payment_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment
    ADD CONSTRAINT payment_pkey PRIMARY KEY (id);


--
-- Name: payments payments_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payments
    ADD CONSTRAINT payments_pkey PRIMARY KEY (id);


--
-- Name: performa_invoice performa_invoice_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.performa_invoice
    ADD CONSTRAINT performa_invoice_pkey PRIMARY KEY (id);


--
-- Name: product product_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.product
    ADD CONSTRAINT product_pkey PRIMARY KEY (id);


--
-- Name: product product_sku_code_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.product
    ADD CONSTRAINT product_sku_code_key UNIQUE (sku_code);


--
-- Name: production_component production_component_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.production_component
    ADD CONSTRAINT production_component_pkey PRIMARY KEY (id);


--
-- Name: production_line production_line_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.production_line
    ADD CONSTRAINT production_line_pkey PRIMARY KEY (id);


--
-- Name: purchase_order purchase_order_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_pkey PRIMARY KEY (id);


--
-- Name: purchase_order purchase_order_po_number_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_po_number_key UNIQUE (po_number);


--
-- Name: raw_material raw_material_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_pkey PRIMARY KEY (id);


--
-- Name: raw_material raw_material_serial_number_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_serial_number_key UNIQUE (serial_number);


--
-- Name: raw_materials_summary raw_materials_summary_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_materials_summary
    ADD CONSTRAINT raw_materials_summary_pkey PRIMARY KEY (id);


--
-- Name: rolls rolls_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rolls
    ADD CONSTRAINT rolls_pkey PRIMARY KEY (id);


--
-- Name: router_access router_access_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.router_access
    ADD CONSTRAINT router_access_pkey PRIMARY KEY (id);


--
-- Name: sheet_carton sheet_carton_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sheet_carton
    ADD CONSTRAINT sheet_carton_pkey PRIMARY KEY (id);


--
-- Name: stitching_material stitching_material_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stitching_material
    ADD CONSTRAINT stitching_material_pkey PRIMARY KEY (id);


--
-- Name: storage_batch storage_batch_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage_batch
    ADD CONSTRAINT storage_batch_pkey PRIMARY KEY (id);


--
-- Name: storage storage_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage
    ADD CONSTRAINT storage_pkey PRIMARY KEY (id);


--
-- Name: supplier supplier_code_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier
    ADD CONSTRAINT supplier_code_key UNIQUE (code);


--
-- Name: supplier_component supplier_component_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component
    ADD CONSTRAINT supplier_component_pkey PRIMARY KEY (id);


--
-- Name: supplier_currency_account supplier_currency_account_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_currency_account
    ADD CONSTRAINT supplier_currency_account_pkey PRIMARY KEY (id);


--
-- Name: supplier supplier_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier
    ADD CONSTRAINT supplier_pkey PRIMARY KEY (id);


--
-- Name: supplier_product supplier_product_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product
    ADD CONSTRAINT supplier_product_pkey PRIMARY KEY (id);


--
-- Name: tape tape_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape
    ADD CONSTRAINT tape_pkey PRIMARY KEY (id);


--
-- Name: tape_summary tape_summary_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape_summary
    ADD CONSTRAINT tape_summary_pkey PRIMARY KEY (id);


--
-- Name: ton_price_history ton_price_history_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ton_price_history
    ADD CONSTRAINT ton_price_history_pkey PRIMARY KEY (id);


--
-- Name: employee_department uix_employee_department; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee_department
    ADD CONSTRAINT uix_employee_department UNIQUE (employee_id, department_id);


--
-- Name: supplier_product uq_supplier_account_product; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product
    ADD CONSTRAINT uq_supplier_account_product UNIQUE (supplier_currency_account_id, product_id);


--
-- Name: supplier uq_supplier_name_type; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier
    ADD CONSTRAINT uq_supplier_name_type UNIQUE (supplier_name, type);


--
-- Name: ix_accounting_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_accounting_id ON public.accounting USING btree (id);


--
-- Name: ix_adhesives_glue_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_adhesives_glue_id ON public.adhesives_glue USING btree (id);


--
-- Name: ix_chemicals_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_chemicals_id ON public.chemicals USING btree (id);


--
-- Name: ix_client_job_orders_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_client_job_orders_id ON public.client_job_orders USING btree (id);


--
-- Name: ix_component_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_component_id ON public.component USING btree (id);


--
-- Name: ix_component_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_component_invoice_id ON public.component_invoice USING btree (id);


--
-- Name: ix_component_payment_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_component_payment_id ON public.component_payment USING btree (id);


--
-- Name: ix_component_price_history_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_component_price_history_id ON public.component_price_history USING btree (id);


--
-- Name: ix_component_purchase_order_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_component_purchase_order_id ON public.component_purchase_order USING btree (id);


--
-- Name: ix_component_sku_code; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX ix_component_sku_code ON public.component USING btree (sku_code);


--
-- Name: ix_currency_account_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_currency_account_id ON public.currency_account USING btree (id);


--
-- Name: ix_final_item_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_final_item_invoice_id ON public.final_item_invoice USING btree (id);


--
-- Name: ix_flut_roll_paper_associations_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_flut_roll_paper_associations_id ON public.flut_roll_paper_associations USING btree (id);


--
-- Name: ix_form_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_form_id ON public.form USING btree (id);


--
-- Name: ix_goods_received_notes_grn_number; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX ix_goods_received_notes_grn_number ON public.goods_received_notes USING btree (grn_number);


--
-- Name: ix_goods_received_notes_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_goods_received_notes_id ON public.goods_received_notes USING btree (id);


--
-- Name: ix_gsm_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_gsm_id ON public.gsm USING btree (id);


--
-- Name: ix_inks_and_solvents_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_inks_and_solvents_id ON public.inks_and_solvents USING btree (id);


--
-- Name: ix_invoice_file_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_invoice_file_id ON public.invoice_file USING btree (id);


--
-- Name: ix_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_invoice_id ON public.invoice USING btree (id);


--
-- Name: ix_item_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_item_invoice_id ON public.item_invoice USING btree (id);


--
-- Name: ix_job_order_american_box_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_american_box_created_at ON public.job_order_american_box USING btree (created_at);


--
-- Name: ix_job_order_american_box_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_american_box_id ON public.job_order_american_box USING btree (id);


--
-- Name: ix_job_order_american_box_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_american_box_status ON public.job_order_american_box USING btree (status);


--
-- Name: ix_job_order_american_box_status_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_american_box_status_created_at ON public.job_order_american_box USING btree (status, created_at);


--
-- Name: ix_job_order_analytics_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_analytics_id ON public.job_order_analytics USING btree (id);


--
-- Name: ix_job_order_flut_rolls_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_flut_rolls_id ON public.job_order_flut_rolls USING btree (id);


--
-- Name: ix_job_order_layers_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_layers_id ON public.job_order_layers USING btree (id);


--
-- Name: ix_job_order_portal_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_portal_id ON public.job_order_portal USING btree (id);


--
-- Name: ix_job_order_rolls_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_rolls_created_at ON public.job_order_rolls USING btree (created_at);


--
-- Name: ix_job_order_rolls_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_rolls_id ON public.job_order_rolls USING btree (id);


--
-- Name: ix_job_order_rolls_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_rolls_status ON public.job_order_rolls USING btree (status);


--
-- Name: ix_job_order_rolls_status_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_rolls_status_created_at ON public.job_order_rolls USING btree (status, created_at);


--
-- Name: ix_job_order_sheet_carton_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_sheet_carton_created_at ON public.job_order_sheet_carton USING btree (created_at);


--
-- Name: ix_job_order_sheet_carton_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_sheet_carton_id ON public.job_order_sheet_carton USING btree (id);


--
-- Name: ix_job_order_sheet_carton_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_sheet_carton_status ON public.job_order_sheet_carton USING btree (status);


--
-- Name: ix_job_order_sheet_carton_status_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_sheet_carton_status_created_at ON public.job_order_sheet_carton USING btree (status, created_at);


--
-- Name: ix_job_order_steps_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_order_steps_id ON public.job_order_steps USING btree (id);


--
-- Name: ix_job_orders_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_orders_created_at ON public.job_orders USING btree (created_at);


--
-- Name: ix_job_orders_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_orders_id ON public.job_orders USING btree (id);


--
-- Name: ix_job_orders_status; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_orders_status ON public.job_orders USING btree (status);


--
-- Name: ix_job_orders_status_created_at; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_job_orders_status_created_at ON public.job_orders USING btree (status, created_at);


--
-- Name: ix_order_portal_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_order_portal_id ON public.order_portal USING btree (id);


--
-- Name: ix_order_steps_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_order_steps_id ON public.order_steps USING btree (id);


--
-- Name: ix_packaging_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_packaging_id ON public.packaging USING btree (id);


--
-- Name: ix_packing_list_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_packing_list_id ON public.packing_list USING btree (id);


--
-- Name: ix_packing_list_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_packing_list_invoice_id ON public.packing_list_invoice USING btree (id);


--
-- Name: ix_packing_list_item_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_packing_list_item_id ON public.packing_list_item USING btree (id);


--
-- Name: ix_paper_rolls_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_paper_rolls_id ON public.paper_rolls USING btree (id);


--
-- Name: ix_paper_type_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_paper_type_id ON public.paper_type USING btree (id);


--
-- Name: ix_payment_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_payment_id ON public.payment USING btree (id);


--
-- Name: ix_payment_method_attributes_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_payment_method_attributes_id ON public.payment_method_attributes USING btree (id);


--
-- Name: ix_payment_methods_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_payment_methods_id ON public.payment_methods USING btree (id);


--
-- Name: ix_payments_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_payments_id ON public.payments USING btree (id);


--
-- Name: ix_performa_invoice_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_performa_invoice_id ON public.performa_invoice USING btree (id);


--
-- Name: ix_production_component_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_production_component_id ON public.production_component USING btree (id);


--
-- Name: ix_production_line_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_production_line_id ON public.production_line USING btree (id);


--
-- Name: ix_purchase_order_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_purchase_order_id ON public.purchase_order USING btree (id);


--
-- Name: ix_qc_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_qc_id ON public.qc USING btree (id);


--
-- Name: ix_router_access_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_router_access_id ON public.router_access USING btree (id);


--
-- Name: ix_stitching_material_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_stitching_material_id ON public.stitching_material USING btree (id);


--
-- Name: ix_storage_batch_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_storage_batch_id ON public.storage_batch USING btree (id);


--
-- Name: ix_storage_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_storage_id ON public.storage USING btree (id);


--
-- Name: ix_supplier_component_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_supplier_component_id ON public.supplier_component USING btree (id);


--
-- Name: ix_tape_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_tape_id ON public.tape USING btree (id);


--
-- Name: ix_tape_summary_id; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX ix_tape_summary_id ON public.tape_summary USING btree (id);


--
-- Name: ux_production_joborder_step; Type: INDEX; Schema: public; Owner: -
--

CREATE UNIQUE INDEX ux_production_joborder_step ON public.production_line USING btree (job_order_id, step_id);


--
-- Name: adhesives_glue adhesives_after_insert; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER adhesives_after_insert AFTER INSERT ON public.adhesives_glue FOR EACH ROW EXECUTE FUNCTION public.trg_adhesives_to_production_component();


--
-- Name: chemicals chemicals_after_insert; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER chemicals_after_insert AFTER INSERT ON public.chemicals FOR EACH ROW EXECUTE FUNCTION public.trg_chemicals_to_production_component();


--
-- Name: inks_and_solvents ink_after_insert; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER ink_after_insert AFTER INSERT ON public.inks_and_solvents FOR EACH ROW EXECUTE FUNCTION public.trg_ink_to_production_component();


--
-- Name: packaging packaging_after_insert; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER packaging_after_insert AFTER INSERT ON public.packaging FOR EACH ROW EXECUTE FUNCTION public.trg_packaging_to_production_component();


--
-- Name: american_box set_timestamp_american_box; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_american_box BEFORE UPDATE ON public.american_box FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: client_account set_timestamp_client_account; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_client_account BEFORE UPDATE ON public.client_account FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: flut set_timestamp_flut; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_flut BEFORE UPDATE ON public.flut FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: item_invoice set_timestamp_item_invoice; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_item_invoice BEFORE UPDATE ON public.item_invoice FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: rolls set_timestamp_rolls; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_rolls BEFORE UPDATE ON public.rolls FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: sheet_carton set_timestamp_sheet_carton; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER set_timestamp_sheet_carton BEFORE UPDATE ON public.sheet_carton FOR EACH ROW EXECUTE FUNCTION public.update_modified_column();


--
-- Name: stitching_material stitching_material_after_insert; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER stitching_material_after_insert AFTER INSERT ON public.stitching_material FOR EACH ROW EXECUTE FUNCTION public.trg_stitching_material_to_production_component();


--
-- Name: tape tape_summary_trigger; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER tape_summary_trigger AFTER INSERT OR DELETE OR UPDATE ON public.tape FOR EACH ROW EXECUTE FUNCTION public.update_tape_summary();


--
-- Name: raw_material trg_sync_raw_material_summary_update; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER trg_sync_raw_material_summary_update AFTER UPDATE OF quantity, weight ON public.raw_material FOR EACH ROW EXECUTE FUNCTION public.sync_raw_material_summary_update();


--
-- Name: job_order_american_box trg_update_job_order_american_box; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER trg_update_job_order_american_box BEFORE UPDATE ON public.job_order_american_box FOR EACH ROW EXECUTE FUNCTION public.update_timestamp();


--
-- Name: job_order_rolls trg_update_job_order_rolls; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER trg_update_job_order_rolls BEFORE UPDATE ON public.job_order_rolls FOR EACH ROW EXECUTE FUNCTION public.update_timestamp();


--
-- Name: job_order_sheet_carton trg_update_job_order_sheet_carton; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER trg_update_job_order_sheet_carton BEFORE UPDATE ON public.job_order_sheet_carton FOR EACH ROW EXECUTE FUNCTION public.update_timestamp();


--
-- Name: paper_rolls trigger_set_status_used; Type: TRIGGER; Schema: public; Owner: -
--

CREATE TRIGGER trigger_set_status_used BEFORE INSERT OR UPDATE ON public.paper_rolls FOR EACH ROW EXECUTE FUNCTION public.set_status_used_when_weight_zero();


--
-- Name: accounting accounting_client_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.accounting
    ADD CONSTRAINT accounting_client_account_id_fkey FOREIGN KEY (client_account_id) REFERENCES public.client_account(id) ON DELETE CASCADE;


--
-- Name: adhesives_glue adhesives_glue_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adhesives_glue
    ADD CONSTRAINT adhesives_glue_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: adhesives_glue adhesives_glue_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adhesives_glue
    ADD CONSTRAINT adhesives_glue_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: adhesives_glue adhesives_glue_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.adhesives_glue
    ADD CONSTRAINT adhesives_glue_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: american_box american_box_accounting_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.american_box
    ADD CONSTRAINT american_box_accounting_currency_account_id_fkey FOREIGN KEY (accounting_currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: american_box american_box_form_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.american_box
    ADD CONSTRAINT american_box_form_id_fkey FOREIGN KEY (form_id) REFERENCES public.form(id);


--
-- Name: chemicals chemicals_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chemicals
    ADD CONSTRAINT chemicals_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: chemicals chemicals_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chemicals
    ADD CONSTRAINT chemicals_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: chemicals chemicals_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.chemicals
    ADD CONSTRAINT chemicals_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: client_job_orders client_job_orders_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_job_orders
    ADD CONSTRAINT client_job_orders_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client_account(id) ON DELETE CASCADE;


--
-- Name: client_job_orders client_job_orders_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.client_job_orders
    ADD CONSTRAINT client_job_orders_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: component_invoice component_invoice_component_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice
    ADD CONSTRAINT component_invoice_component_id_fkey FOREIGN KEY (component_id) REFERENCES public.component(id);


--
-- Name: component_invoice component_invoice_component_purchase_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice
    ADD CONSTRAINT component_invoice_component_purchase_order_id_fkey FOREIGN KEY (component_purchase_order_id) REFERENCES public.component_purchase_order(id);


--
-- Name: component_invoice component_invoice_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice
    ADD CONSTRAINT component_invoice_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: component_invoice component_invoice_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_invoice
    ADD CONSTRAINT component_invoice_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: component_payment component_payment_component_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_payment
    ADD CONSTRAINT component_payment_component_invoice_id_fkey FOREIGN KEY (component_invoice_id) REFERENCES public.component_invoice(id);


--
-- Name: component_payment component_payment_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_payment
    ADD CONSTRAINT component_payment_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: component_payment component_payment_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_payment
    ADD CONSTRAINT component_payment_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: component_price_history component_price_history_changed_by_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_price_history
    ADD CONSTRAINT component_price_history_changed_by_fkey FOREIGN KEY (changed_by) REFERENCES public.employee(id);


--
-- Name: component_price_history component_price_history_supplier_component_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_price_history
    ADD CONSTRAINT component_price_history_supplier_component_id_fkey FOREIGN KEY (supplier_component_id) REFERENCES public.supplier_component(id) ON DELETE CASCADE;


--
-- Name: component_purchase_order component_purchase_order_component_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_component_id_fkey FOREIGN KEY (component_id) REFERENCES public.component(id);


--
-- Name: component_purchase_order component_purchase_order_created_by_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_created_by_fkey FOREIGN KEY (created_by) REFERENCES public.employee(id);


--
-- Name: component_purchase_order component_purchase_order_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id) ON DELETE CASCADE;


--
-- Name: component_purchase_order component_purchase_order_supplier_component_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_supplier_component_id_fkey FOREIGN KEY (supplier_component_id) REFERENCES public.supplier_component(id);


--
-- Name: component_purchase_order component_purchase_order_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.component_purchase_order
    ADD CONSTRAINT component_purchase_order_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: currency_account currency_account_accounting_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.currency_account
    ADD CONSTRAINT currency_account_accounting_id_fkey FOREIGN KEY (accounting_id) REFERENCES public.accounting(id) ON DELETE CASCADE;


--
-- Name: currency_account currency_account_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.currency_account
    ADD CONSTRAINT currency_account_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client_account(id) ON DELETE CASCADE;


--
-- Name: employee_department employee_department_department_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee_department
    ADD CONSTRAINT employee_department_department_id_fkey FOREIGN KEY (department_id) REFERENCES public.department(id) ON DELETE CASCADE;


--
-- Name: employee_department employee_department_employee_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.employee_department
    ADD CONSTRAINT employee_department_employee_id_fkey FOREIGN KEY (employee_id) REFERENCES public.employee(id) ON DELETE CASCADE;


--
-- Name: final_item_invoice final_item_invoice_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client_account(id);


--
-- Name: final_item_invoice final_item_invoice_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_currency_account_id_fkey FOREIGN KEY (currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: final_item_invoice final_item_invoice_job_order_american_box_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_job_order_american_box_id_fkey FOREIGN KEY (job_order_american_box_id) REFERENCES public.job_order_american_box(id);


--
-- Name: final_item_invoice final_item_invoice_job_order_rolls_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_job_order_rolls_id_fkey FOREIGN KEY (job_order_rolls_id) REFERENCES public.job_order_rolls(id);


--
-- Name: final_item_invoice final_item_invoice_job_order_sheet_carton_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_job_order_sheet_carton_id_fkey FOREIGN KEY (job_order_sheet_carton_id) REFERENCES public.job_order_sheet_carton(id);


--
-- Name: final_item_invoice final_item_invoice_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.final_item_invoice
    ADD CONSTRAINT final_item_invoice_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.employee(id);


--
-- Name: american_box fk_client_american_box; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.american_box
    ADD CONSTRAINT fk_client_american_box FOREIGN KEY (client_id) REFERENCES public.client_account(id);


--
-- Name: rolls fk_client_rolls; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rolls
    ADD CONSTRAINT fk_client_rolls FOREIGN KEY (client_id) REFERENCES public.client_account(id);


--
-- Name: sheet_carton fk_client_sheet_carton; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sheet_carton
    ADD CONSTRAINT fk_client_sheet_carton FOREIGN KEY (client_id) REFERENCES public.client_account(id);


--
-- Name: flut fk_flut_americanbox; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut
    ADD CONSTRAINT fk_flut_americanbox FOREIGN KEY (american_box_id) REFERENCES public.american_box(id);


--
-- Name: flut fk_flut_roll; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut
    ADD CONSTRAINT fk_flut_roll FOREIGN KEY (roll_id) REFERENCES public.rolls(id);


--
-- Name: flut fk_flut_sheetcarton; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut
    ADD CONSTRAINT fk_flut_sheetcarton FOREIGN KEY (sheet_carton_id) REFERENCES public.sheet_carton(id);


--
-- Name: item_invoice fk_invoice_jo_ab; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT fk_invoice_jo_ab FOREIGN KEY (job_order_american_box_id) REFERENCES public.job_order_american_box(id) ON DELETE SET NULL;


--
-- Name: item_invoice fk_invoice_jo_roll; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT fk_invoice_jo_roll FOREIGN KEY (job_order_rolls_id) REFERENCES public.job_order_rolls(id) ON DELETE SET NULL;


--
-- Name: item_invoice fk_invoice_jo_sc; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT fk_invoice_jo_sc FOREIGN KEY (job_order_sheet_carton_id) REFERENCES public.job_order_sheet_carton(id) ON DELETE SET NULL;


--
-- Name: job_order_american_box fk_jo_ab_box; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_american_box
    ADD CONSTRAINT fk_jo_ab_box FOREIGN KEY (american_box_id) REFERENCES public.american_box(id) ON DELETE CASCADE;


--
-- Name: job_order_american_box fk_jo_ab_job_order; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_american_box
    ADD CONSTRAINT fk_jo_ab_job_order FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_rolls fk_jo_r_job_order; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_rolls
    ADD CONSTRAINT fk_jo_r_job_order FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_rolls fk_jo_r_roll; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_rolls
    ADD CONSTRAINT fk_jo_r_roll FOREIGN KEY (roll_id) REFERENCES public.rolls(id) ON DELETE CASCADE;


--
-- Name: job_order_sheet_carton fk_jo_sc_carton; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_sheet_carton
    ADD CONSTRAINT fk_jo_sc_carton FOREIGN KEY (sheet_carton_id) REFERENCES public.sheet_carton(id) ON DELETE CASCADE;


--
-- Name: job_order_sheet_carton fk_jo_sc_job_order; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_sheet_carton
    ADD CONSTRAINT fk_jo_sc_job_order FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_portal fk_job_order; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_portal
    ADD CONSTRAINT fk_job_order FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_portal fk_order_portal; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_portal
    ADD CONSTRAINT fk_order_portal FOREIGN KEY (order_portal_id) REFERENCES public.order_portal(id) ON DELETE CASCADE;


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_flute_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_flute_id_fkey FOREIGN KEY (flute_id) REFERENCES public.flut(id);


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id);


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_job_order_layer_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_job_order_layer_id_fkey FOREIGN KEY (job_order_layer_id) REFERENCES public.job_order_layers(id) ON DELETE CASCADE;


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_paper_roll_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_paper_roll_id_fkey FOREIGN KEY (paper_roll_id) REFERENCES public.paper_rolls(id);


--
-- Name: flut_roll_paper_associations flut_roll_paper_associations_user_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.flut_roll_paper_associations
    ADD CONSTRAINT flut_roll_paper_associations_user_id_fkey FOREIGN KEY (user_id) REFERENCES public.employee(id);


--
-- Name: goods_received_notes goods_received_notes_batch_no_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goods_received_notes
    ADD CONSTRAINT goods_received_notes_batch_no_fkey FOREIGN KEY (batch_no) REFERENCES public.raw_material(id) ON DELETE CASCADE;


--
-- Name: goods_received_notes goods_received_notes_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goods_received_notes
    ADD CONSTRAINT goods_received_notes_product_id_fkey FOREIGN KEY (product_id) REFERENCES public.product(id) ON DELETE CASCADE;


--
-- Name: goods_received_notes goods_received_notes_purchase_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.goods_received_notes
    ADD CONSTRAINT goods_received_notes_purchase_order_id_fkey FOREIGN KEY (purchase_order_id) REFERENCES public.purchase_order(id) ON DELETE CASCADE;


--
-- Name: inks_and_solvents inks_and_solvents_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inks_and_solvents
    ADD CONSTRAINT inks_and_solvents_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: inks_and_solvents inks_and_solvents_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inks_and_solvents
    ADD CONSTRAINT inks_and_solvents_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: inks_and_solvents inks_and_solvents_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.inks_and_solvents
    ADD CONSTRAINT inks_and_solvents_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: invoice_file invoice_file_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice_file
    ADD CONSTRAINT invoice_file_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES public.invoice(id);


--
-- Name: invoice invoice_purchase_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_purchase_order_id_fkey FOREIGN KEY (purchase_order_id) REFERENCES public.purchase_order(id);


--
-- Name: invoice invoice_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: invoice invoice_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.invoice
    ADD CONSTRAINT invoice_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: item_invoice item_invoice_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT item_invoice_currency_account_id_fkey FOREIGN KEY (currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: item_invoice item_invoice_payment_type_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.item_invoice
    ADD CONSTRAINT item_invoice_payment_type_fkey FOREIGN KEY (payment_type) REFERENCES public.payment_methods(id);


--
-- Name: job_order_analytics job_order_analytics_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_analytics
    ADD CONSTRAINT job_order_analytics_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_american_box_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_american_box_id_fkey FOREIGN KEY (american_box_id) REFERENCES public.job_order_american_box(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_flut_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_flut_id_fkey FOREIGN KEY (flut_id) REFERENCES public.flut(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_paper_roll_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_paper_roll_id_fkey FOREIGN KEY (paper_roll_id) REFERENCES public.paper_rolls(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_roll_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_roll_id_fkey FOREIGN KEY (roll_id) REFERENCES public.job_order_rolls(id) ON DELETE CASCADE;


--
-- Name: job_order_flut_rolls job_order_flut_rolls_sheet_carton_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_flut_rolls
    ADD CONSTRAINT job_order_flut_rolls_sheet_carton_id_fkey FOREIGN KEY (sheet_carton_id) REFERENCES public.job_order_sheet_carton(id) ON DELETE CASCADE;


--
-- Name: job_order_layers job_order_layers_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_layers
    ADD CONSTRAINT job_order_layers_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: job_order_steps job_order_steps_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.job_order_steps
    ADD CONSTRAINT job_order_steps_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: order_portal order_portal_american_box_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_american_box_id_fkey FOREIGN KEY (american_box_id) REFERENCES public.american_box(id);


--
-- Name: order_portal order_portal_client_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_client_id_fkey FOREIGN KEY (client_id) REFERENCES public.client_account(id);


--
-- Name: order_portal order_portal_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id);


--
-- Name: order_portal order_portal_rolls_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_rolls_id_fkey FOREIGN KEY (rolls_id) REFERENCES public.rolls(id);


--
-- Name: order_portal order_portal_sheet_carton_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_portal
    ADD CONSTRAINT order_portal_sheet_carton_id_fkey FOREIGN KEY (sheet_carton_id) REFERENCES public.sheet_carton(id);


--
-- Name: order_steps order_steps_american_box_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_steps
    ADD CONSTRAINT order_steps_american_box_id_fkey FOREIGN KEY (american_box_id) REFERENCES public.american_box(id);


--
-- Name: order_steps order_steps_roll_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_steps
    ADD CONSTRAINT order_steps_roll_id_fkey FOREIGN KEY (roll_id) REFERENCES public.rolls(id);


--
-- Name: order_steps order_steps_sheet_carton_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.order_steps
    ADD CONSTRAINT order_steps_sheet_carton_id_fkey FOREIGN KEY (sheet_carton_id) REFERENCES public.sheet_carton(id);


--
-- Name: packaging packaging_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packaging
    ADD CONSTRAINT packaging_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: packaging packaging_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packaging
    ADD CONSTRAINT packaging_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: packaging packaging_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packaging
    ADD CONSTRAINT packaging_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: packing_list_invoice packing_list_invoice_packing_list_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_invoice
    ADD CONSTRAINT packing_list_invoice_packing_list_id_fkey FOREIGN KEY (packing_list_id) REFERENCES public.packing_list(id);


--
-- Name: packing_list_item packing_list_item_packing_list_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.packing_list_item
    ADD CONSTRAINT packing_list_item_packing_list_id_fkey FOREIGN KEY (packing_list_id) REFERENCES public.packing_list(id);


--
-- Name: paper_rolls paper_rolls_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls
    ADD CONSTRAINT paper_rolls_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.purchase_order(id);


--
-- Name: paper_rolls paper_rolls_raw_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls
    ADD CONSTRAINT paper_rolls_raw_id_fkey FOREIGN KEY (raw_id) REFERENCES public.raw_material(id) ON DELETE CASCADE;


--
-- Name: paper_rolls paper_rolls_summary_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.paper_rolls
    ADD CONSTRAINT paper_rolls_summary_id_fkey FOREIGN KEY (summary_id) REFERENCES public.raw_materials_summary(id) ON DELETE CASCADE;


--
-- Name: payment payment_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment
    ADD CONSTRAINT payment_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES public.invoice(id);


--
-- Name: payment_method_attributes payment_method_attributes_payment_method_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment_method_attributes
    ADD CONSTRAINT payment_method_attributes_payment_method_id_fkey FOREIGN KEY (payment_method_id) REFERENCES public.payment_methods(id);


--
-- Name: payment payment_payment_method_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment
    ADD CONSTRAINT payment_payment_method_id_fkey FOREIGN KEY (payment_method_id) REFERENCES public.payment_methods(id);


--
-- Name: payment payment_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payment
    ADD CONSTRAINT payment_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: payments payments_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payments
    ADD CONSTRAINT payments_currency_account_id_fkey FOREIGN KEY (currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: payments payments_invoice_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payments
    ADD CONSTRAINT payments_invoice_id_fkey FOREIGN KEY (invoice_id) REFERENCES public.final_item_invoice(id) ON DELETE CASCADE;


--
-- Name: payments payments_payment_method_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.payments
    ADD CONSTRAINT payments_payment_method_id_fkey FOREIGN KEY (payment_method_id) REFERENCES public.payment_methods(id);


--
-- Name: performa_invoice performa_invoice_accounting_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.performa_invoice
    ADD CONSTRAINT performa_invoice_accounting_id_fkey FOREIGN KEY (accounting_id) REFERENCES public.accounting(id);


--
-- Name: performa_invoice performa_invoice_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.performa_invoice
    ADD CONSTRAINT performa_invoice_currency_account_id_fkey FOREIGN KEY (currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: performa_invoice performa_invoice_payment_type_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.performa_invoice
    ADD CONSTRAINT performa_invoice_payment_type_fkey FOREIGN KEY (payment_type) REFERENCES public.payment_methods(id);


--
-- Name: production_line production_line_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.production_line
    ADD CONSTRAINT production_line_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id) ON DELETE CASCADE;


--
-- Name: production_line production_line_step_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.production_line
    ADD CONSTRAINT production_line_step_id_fkey FOREIGN KEY (step_id) REFERENCES public.order_steps(id) ON DELETE CASCADE;


--
-- Name: purchase_order purchase_order_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_product_id_fkey FOREIGN KEY (product_id) REFERENCES public.product(id);


--
-- Name: purchase_order purchase_order_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: purchase_order purchase_order_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: purchase_order purchase_order_supplier_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.purchase_order
    ADD CONSTRAINT purchase_order_supplier_product_id_fkey FOREIGN KEY (supplier_product_id) REFERENCES public.supplier_product(id);


--
-- Name: qc qc_american_box_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.qc
    ADD CONSTRAINT qc_american_box_job_order_id_fkey FOREIGN KEY (american_box_job_order_id) REFERENCES public.job_order_american_box(id);


--
-- Name: qc qc_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.qc
    ADD CONSTRAINT qc_job_order_id_fkey FOREIGN KEY (job_order_id) REFERENCES public.job_orders(id);


--
-- Name: qc qc_rolls_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.qc
    ADD CONSTRAINT qc_rolls_job_order_id_fkey FOREIGN KEY (rolls_job_order_id) REFERENCES public.job_order_rolls(id);


--
-- Name: qc qc_sheet_carton_job_order_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.qc
    ADD CONSTRAINT qc_sheet_carton_job_order_id_fkey FOREIGN KEY (sheet_carton_job_order_id) REFERENCES public.job_order_sheet_carton(id);


--
-- Name: raw_material raw_material_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.purchase_order(id);


--
-- Name: raw_material raw_material_summary_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_summary_id_fkey FOREIGN KEY (summary_id) REFERENCES public.raw_materials_summary(id) ON DELETE SET NULL;


--
-- Name: raw_material raw_material_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: raw_material raw_material_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_material
    ADD CONSTRAINT raw_material_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: raw_materials_summary raw_materials_summary_supp_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.raw_materials_summary
    ADD CONSTRAINT raw_materials_summary_supp_id_fkey FOREIGN KEY (supp_id) REFERENCES public.supplier(id);


--
-- Name: rolls rolls_accounting_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rolls
    ADD CONSTRAINT rolls_accounting_currency_account_id_fkey FOREIGN KEY (accounting_currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: rolls rolls_form_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rolls
    ADD CONSTRAINT rolls_form_id_fkey FOREIGN KEY (form_id) REFERENCES public.form(id);


--
-- Name: router_access router_access_department_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.router_access
    ADD CONSTRAINT router_access_department_id_fkey FOREIGN KEY (department_id) REFERENCES public.department(id) ON DELETE CASCADE;


--
-- Name: sheet_carton sheet_carton_accounting_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sheet_carton
    ADD CONSTRAINT sheet_carton_accounting_currency_account_id_fkey FOREIGN KEY (accounting_currency_account_id) REFERENCES public.currency_account(id);


--
-- Name: sheet_carton sheet_carton_form_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sheet_carton
    ADD CONSTRAINT sheet_carton_form_id_fkey FOREIGN KEY (form_id) REFERENCES public.form(id);


--
-- Name: stitching_material stitching_material_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stitching_material
    ADD CONSTRAINT stitching_material_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: stitching_material stitching_material_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stitching_material
    ADD CONSTRAINT stitching_material_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: stitching_material stitching_material_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stitching_material
    ADD CONSTRAINT stitching_material_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: storage_batch storage_batch_storage_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage_batch
    ADD CONSTRAINT storage_batch_storage_id_fkey FOREIGN KEY (storage_id) REFERENCES public.storage(id);


--
-- Name: storage storage_job_order_american_box_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage
    ADD CONSTRAINT storage_job_order_american_box_id_fkey FOREIGN KEY (job_order_american_box_id) REFERENCES public.job_order_american_box(id);


--
-- Name: storage storage_job_order_rolls_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage
    ADD CONSTRAINT storage_job_order_rolls_id_fkey FOREIGN KEY (job_order_rolls_id) REFERENCES public.job_order_rolls(id);


--
-- Name: storage storage_job_order_sheet_carton_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.storage
    ADD CONSTRAINT storage_job_order_sheet_carton_id_fkey FOREIGN KEY (job_order_sheet_carton_id) REFERENCES public.job_order_sheet_carton(id);


--
-- Name: supplier_component supplier_component_component_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component
    ADD CONSTRAINT supplier_component_component_id_fkey FOREIGN KEY (component_id) REFERENCES public.component(id) ON DELETE RESTRICT;


--
-- Name: supplier_component supplier_component_last_price_updated_by_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component
    ADD CONSTRAINT supplier_component_last_price_updated_by_fkey FOREIGN KEY (last_price_updated_by) REFERENCES public.employee(id);


--
-- Name: supplier_component supplier_component_supp_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component
    ADD CONSTRAINT supplier_component_supp_currency_account_id_fkey FOREIGN KEY (supp_currency_account_id) REFERENCES public.supplier_currency_account(id) ON DELETE CASCADE;


--
-- Name: supplier_component supplier_component_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_component
    ADD CONSTRAINT supplier_component_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: supplier_currency_account supplier_currency_account_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_currency_account
    ADD CONSTRAINT supplier_currency_account_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: supplier_product supplier_product_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product
    ADD CONSTRAINT supplier_product_product_id_fkey FOREIGN KEY (product_id) REFERENCES public.product(id) ON DELETE RESTRICT;


--
-- Name: supplier_product supplier_product_supplier_currenct_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product
    ADD CONSTRAINT supplier_product_supplier_currenct_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id) ON DELETE CASCADE;


--
-- Name: supplier_product supplier_product_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.supplier_product
    ADD CONSTRAINT supplier_product_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id) ON DELETE CASCADE;


--
-- Name: tape tape_po_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape
    ADD CONSTRAINT tape_po_id_fkey FOREIGN KEY (po_id) REFERENCES public.component_purchase_order(id);


--
-- Name: tape tape_supplier_currency_account_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape
    ADD CONSTRAINT tape_supplier_currency_account_id_fkey FOREIGN KEY (supplier_currency_account_id) REFERENCES public.supplier_currency_account(id);


--
-- Name: tape tape_supplier_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.tape
    ADD CONSTRAINT tape_supplier_id_fkey FOREIGN KEY (supplier_id) REFERENCES public.supplier(id);


--
-- Name: ton_price_history ton_price_history_supplier_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.ton_price_history
    ADD CONSTRAINT ton_price_history_supplier_product_id_fkey FOREIGN KEY (supplier_product_id) REFERENCES public.supplier_product(id);


--
-- PostgreSQL database dump complete
--

