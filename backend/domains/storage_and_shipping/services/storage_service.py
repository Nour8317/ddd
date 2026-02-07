from typing import List, Optional
from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from zoneinfo import ZoneInfo
from domains.storage_and_shipping.models.packing_list import PackingList
from domains.storage_and_shipping.models.packing_list_item import PackingListItem
from domains.job_order.models.job_order import JobOrder
from domains.job_order.models.job_order_american_box import JobOrderAmericanBox
from domains.job_order.models.job_order_rolls import JobOrderRolls
from domains.job_order.models.job_order_sheet_carton import JobOrderSheetCarton
from domains.job_order.schemas.job_order_items_schema import JobOrderAmericanBoxDetailsOut, JobOrderRollsDetailsOut, JobOrderSheetCartonDetailsOut, QCBase, StorageOut
from domains.job_order.schemas.job_order import JobOrderPortalOut
from domains.admin.models.order_portal import OrderPortal
from domains.admin.schemas.order_portal import OrderPortalRead
from domains.client.models.client import ClientAccount
from domains.client.schemas.client import ClientOut
from domains.qc.models.qc import QC
from domains.items.schemas.american_box import AmericanBoxOut
from domains.items.models.sheet_carton import SheetCarton
from domains.items.schemas.rolls import RollsOut
from domains.items.models.american_box import AmericanBox
from domains.items.models.rolls import Rolls
from domains.items.schemas.sheet_carton import SheetCartonOut
from domains.customer.models.currency_accounts import CurrencyAccount
from domains.storage_and_shipping.repositories.storage import StorageRepository
from domains.storage_and_shipping.models.storage_batch import StorageBatch
from domains.storage_and_shipping.models.storage_batch import StorageBatch
from domains.storage_and_shipping.models.packing_list_invoice import PackingListInvoice
from domains.storage_and_shipping.models.storage import Storage
from domains.storage_and_shipping.schemas.storage import StorageBatchOut, StorageCreate, StorageResponse, StorageShip
from domains.storage_and_shipping.repositories.storage import StorageRepository


class StorageService:
    def __init__(self, db: Session):
        self.db = db
        self.storage_repo = StorageRepository(db)

    def register_storage(self, data: StorageCreate) -> StorageResponse:
        jun_row = None
        item = ""
        if data.serial_number.startswith("ORD-1-"):
            item = "american box"
            jun_row = self.db.query(JobOrderAmericanBox).filter(
                JobOrderAmericanBox.serial_number == data.serial_number, JobOrderAmericanBox.status == "pending for storage"
            ).first()

            if not jun_row:
                raise HTTPException(status_code=400, detail="this item doesnt exist or not pending for storage")
            item_row = self.db.query(AmericanBox).filter(AmericanBox.id == jun_row.american_box_id).first()
            client = self.db.query(ClientAccount).filter(ClientAccount.id == item_row.client_id).first()
            job_order = self.db.query(JobOrder).filter(JobOrder.id == jun_row.job_order_id).first()

            if not job_order:
                raise HTTPException(status_code=404, detail="Job order not found")
            
            order_portal = self.db.query(OrderPortal).filter(
                OrderPortal.job_order_id == job_order.id,
                OrderPortal.american_box_id == jun_row.american_box_id  
            ).first()

            if not order_portal:
                raise HTTPException(status_code=404, detail="Order portal not found")
        elif data.serial_number.startswith("ORD-3-"):
            item = "rolls"

            jun_row = self.db.query(JobOrderRolls).filter(
                JobOrderRolls.serial_number == data.serial_number, JobOrderRolls.status == "pending for storage"
            ).first()
            if not jun_row:
                raise HTTPException(status_code=400, detail="this item doesnt exist or not pending for storage")
            item_row = self.db.query(Rolls).filter(Rolls.id == jun_row.roll_id).first()
            client = self.db.query(ClientAccount).filter(ClientAccount.id == item_row.client_id).first()
            job_order = self.db.query(JobOrder).filter(JobOrder.id == jun_row.job_order_id).first()

            if not job_order:
                raise HTTPException(status_code=404, detail="Job order not found")
            
            order_portal = self.db.query(OrderPortal).filter(OrderPortal.job_order_id == job_order.id, OrderPortal.rolls_id == jun_row.roll_id).first()

            if not order_portal:
                raise HTTPException(status_code=404, detail="Order portal not found")
            
        elif data.serial_number.startswith("ORD-2-"):
            item = "sheet carton"
            jun_row = self.db.query(JobOrderSheetCarton).filter(
                JobOrderSheetCarton.serial_number == data.serial_number, JobOrderSheetCarton.status == "pending for storage"
            ).first()

            if not jun_row:
                raise HTTPException(status_code=400, detail="this item doesnt exist or not pending for storage")
            item_row = self.db.query(SheetCarton).filter(SheetCarton.id == jun_row.sheet_carton_id).first()
            client = self.db.query(ClientAccount).filter(ClientAccount.id == item_row.client_id).first()
            job_order = self.db.query(JobOrder).filter(JobOrder.id == jun_row.job_order_id).first()

            if not job_order:
                raise HTTPException(status_code=404, detail="Job order not found")
            
            order_portal = self.db.query(OrderPortal).filter(OrderPortal.job_order_id == job_order.id, OrderPortal.sheet_carton_id == jun_row.sheet_carton_id).first()
            
            if not order_portal:
                raise HTTPException(status_code=404, detail="Order portal not found")

        if not jun_row:
            raise HTTPException(status_code=404, detail="Junction item not found")


        storage = Storage(
            weight=data.weight,
            item_serial = jun_row.serial_number,
            quantity=data.quantity,
            job_order_american_box_id=jun_row.id if item == "american box" else None,
            job_order_rolls_id=jun_row.id if item == "rolls" else None,
            job_order_sheet_carton_id=jun_row.id if item == "sheet carton" else None,
            created_at = datetime.now(ZoneInfo("Africa/Cairo"))
        )

        self.db.add(storage)
        self.db.flush()
        total_stored_quantity = 0
        for index, batch in enumerate(data.batches, start=1):
            batch_serial = f"{jun_row.serial_number}-B-{index}"
            pallet_index = index 
            status = "Stored"     

            # new_batch = StorageBatch(
            #     quantity=batch.quantity,
            #     batch_serial=batch_serial,
            #     pallet_index=pallet_index,
            #     status=status,
            #     item_type=item,
            #     carton_length = item_row.carton_length if item_row.carton_length else 0,
            #     carton_width = item_row.carton_width if item_row.carton_width else 0,
            #     carton_height = item_row.carton_height if item_row.carton_height else 0,
            #     sheet_length = item_row.sheet_length if item_row.sheet_length else 0,
            #     client_name = client.name,
            #     unit_price = item_row.cost,
            #     storage_id=storage.id,  
            #     created_at=datetime.now(ZoneInfo("Africa/Cairo"))
            # )
            new_batch = StorageBatch(
                quantity=batch.quantity,
                batch_serial=batch_serial,
                pallet_index=pallet_index,
                status=status,
                item_type=item,
                item_name = item_row.item_name,
                carton_length=item_row.carton_length if item == "american box" else None,
                carton_width=item_row.carton_width if item == "american box" else None,
                carton_height=item_row.carton_height if item == "american box" else None,
                sheet_length=item_row.sheet_length if item == "sheet carton" else None,
                
                client_name=client.name,
                unit_price=item_row.cost,
                storage_id=storage.id,
                created_at=datetime.now(ZoneInfo("Africa/Cairo"))
            )

            total_stored_quantity += batch.quantity
            self.db.add(new_batch)


        jun_row.stored_quantity = total_stored_quantity
        jun_row.status = "stored"
        jun_row.stored_at = datetime.now(ZoneInfo("Africa/Cairo"))
        order_portal.status = "stored"

        self.db.commit()
        self.db.refresh(storage)

        return self._build_storage_response(storage)

    def get_all_batches(self):
        batches = self.storage_repo.get_storage_batches()
        if not batches:
            raise HTTPException(status_code=404, detail="no batches found")
        return batches
    
    def get_batch_by_serial(self, serial_number:str):
        batch = self.storage_repo.get_batch_by_batch_serial(serial_number)
        if not batch:
            raise HTTPException(status_code=404, detail="no batch found")
        return batch

    def _build_storage_response(self, storage: Storage) -> StorageResponse:
        item_data = None
        job_order_item = None
        portal_data = None
        client_data = None

        if storage.job_order_american_box:
            item_data = storage.job_order_american_box.american_box
            job_order_item = JobOrderAmericanBoxDetailsOut.model_validate(storage.job_order_american_box)

            portal = storage.job_order_american_box.job_order.order_portal if storage.job_order_american_box.job_order else None
            portal_data = OrderPortalRead.model_validate(portal, from_attributes=True) if portal else None

            clients = storage.job_order_american_box.job_order.clients if storage.job_order_american_box.job_order else []
            client_data = ClientOut.model_validate(clients[0], from_attributes=True) if clients else None

        elif storage.job_order_rolls:
            item_data = storage.job_order_rolls.roll
            job_order_item = JobOrderRollsDetailsOut.model_validate(storage.job_order_rolls)

            portal = storage.job_order_rolls.job_order.order_portal if storage.job_order_rolls.job_order else None
            portal_data = OrderPortalRead.model_validate(portal, from_attributes=True) if portal else None

            clients = storage.job_order_rolls.job_order.clients if storage.job_order_rolls.job_order else []
            client_data = ClientOut.model_validate(clients[0], from_attributes=True) if clients else None

        elif storage.job_order_sheet_carton:
            item_data = storage.job_order_sheet_carton.sheet_carton
            job_order_item = JobOrderSheetCartonDetailsOut.model_validate(storage.job_order_sheet_carton)

            portal = storage.job_order_sheet_carton.job_order.order_portal if storage.job_order_sheet_carton.job_order else None
            portal_data = OrderPortalRead.model_validate(portal, from_attributes=True) if portal else None

            clients = storage.job_order_sheet_carton.job_order.clients if storage.job_order_sheet_carton.job_order else []
            client_data = ClientOut.model_validate(clients[0], from_attributes=True) if clients else None

        batches = []
        for batch in storage.batches:  
            batches.append(StorageBatchOut.model_validate(batch))

        return StorageResponse(
            id=storage.id,
            weight=storage.weight,
            quantity=storage.quantity,
            job_order_american_box_id=storage.job_order_american_box_id,
            job_order_rolls_id=storage.job_order_rolls_id,
            job_order_sheet_carton_id=storage.job_order_sheet_carton_id,
            created_at=storage.created_at,
            item_data=item_data,
            job_order_item=job_order_item,
            portal=portal_data,
            client=client_data,
            batches=batches 
        )


    def get_all_storages(
            self,
            job_order_american_box_id: Optional[int] = None,
            job_order_sheet_carton_id: Optional[int] = None,
            job_order_rolls_id: Optional[int] = None,
        ) -> List[StorageResponse]:
            storages = self.storage_repo.get_all_with_details(
                job_order_american_box_id=job_order_american_box_id,
                job_order_sheet_carton_id=job_order_sheet_carton_id,
                job_order_rolls_id=job_order_rolls_id,
            )
            return [self._build_storage_response(s) for s in storages]

    def ship(self, order: StorageShip, employee_name: str):
        batch_serials = order.serial_numbers
        if not batch_serials:
            raise HTTPException(status_code=400, detail="No batch serials provided")

        now = datetime.now(ZoneInfo("Africa/Cairo")) 

        packing_list = PackingList(
            name=f"PL-{now.strftime('%Y%m%d%H%M%S')}",
            description=f"Items shipped on {now.strftime('%Y%m%d%H%M%S')}",
            number_of_orders=len(batch_serials),
            order_type=order.order_type,
            car_number=order.car_number,
            driver_name=order.driver_name,
            shipped_by=employee_name
        )
        self.db.add(packing_list)
        self.db.flush()   

        shipped_batches = []

        for batch_serial in batch_serials:
            batch_row = (
                self.db.query(StorageBatch)
                .filter(
                    StorageBatch.batch_serial == batch_serial,
                    StorageBatch.status == "Stored"
                )
                .first()
            )

            if not batch_row:
                raise HTTPException(
                    status_code=404,
                    detail=f"Batch {batch_serial} not found or already shipped"
                )

            batch_row.status = "Shipped"
            batch_row.shipped_at = now

            storage = self.db.query(Storage).filter(Storage.id == batch_row.storage_id).first()

            job_order_item = None
            order_type = None
            item = None

            if storage.job_order_american_box_id:
                job_order_item = storage.job_order_american_box_id
                junc = self.db.query(JobOrderAmericanBox).get(job_order_item)
                item = self.db.query(AmericanBox).get(junc.american_box_id)
                order_type = "american_box"

            elif storage.job_order_sheet_carton_id:
                job_order_item = storage.job_order_sheet_carton_id
                junc = self.db.query(JobOrderSheetCarton).get(job_order_item)
                item = self.db.query(SheetCarton).get(junc.sheet_carton_id)
                order_type = "sheet_carton"

            elif storage.job_order_rolls_id:
                job_order_item = storage.job_order_rolls_id
                junc = self.db.query(JobOrderRolls).get(job_order_item)
                item = self.db.query(Rolls).get(junc.roll_id)
                order_type = "rolls"
            
            if storage:
                storage.status = "Shipped"
                storage.shipped_at = now


            junc_model = None
            junc_id = None

            if storage.job_order_american_box_id:
                junc_model = JobOrderAmericanBox
                junc_id = storage.job_order_american_box_id
            elif storage.job_order_sheet_carton_id:
                junc_model = JobOrderSheetCarton
                junc_id = storage.job_order_sheet_carton_id
            elif storage.job_order_rolls_id:
                junc_model = JobOrderRolls
                junc_id = storage.job_order_rolls_id

            if junc_model and junc_id:
                all_storage_rows = self.db.query(Storage).filter(
                    (Storage.job_order_american_box_id == junc_id) if junc_model == JobOrderAmericanBox else
                    (Storage.job_order_sheet_carton_id == junc_id) if junc_model == JobOrderSheetCarton else
                    (Storage.job_order_rolls_id == junc_id)
                ).all()

                all_shipped = all(
                    all(b.status == "Shipped" for b in self.db.query(StorageBatch).filter(StorageBatch.storage_id == s.id).all())
                    for s in all_storage_rows
                )

                if all_shipped:
                    junc_row = self.db.query(junc_model).get(junc_id)
                    junc_row.status = "shipped"
                    junc_row.shipped_at = now

            packing_item = PackingListItem(
                packing_list_id=packing_list.id,
                item_serial=batch_serial,
                item_id=item.id,
                job_order_item_id=job_order_item,
                type=order_type
            )
            self.db.add(packing_item)

            client_name = None
            client_email = None
            client_phone = None
            currency = None

            if item:
                client = self.db.query(ClientAccount).get(item.client_id)
                if client:
                    client_name = client.name
                    client_email = client.email
                    client_phone = client.contact

                currency_obj = self.db.query(CurrencyAccount).get(
                    item.accounting_currency_account_id
                )
                currency = currency_obj.currency if currency_obj else None

            invoice_row = PackingListInvoice(
                packing_list_id=packing_list.id,
                batch_serial=batch_serial,
                job_order_item_id=job_order_item,
                item_name=getattr(item, "item_name", None),
                type=order_type,
                unit_cost=item.cost if item else 0,
                quantity=batch_row.quantity,
                total=(item.cost * batch_row.quantity) if item else 0,
                currency=currency,
                client_name=client_name,
                client_email=client_email,
                client_phone=client_phone
            )
            self.db.add(invoice_row)

            shipped_batches.append(batch_serial)

        self.db.commit()

        return {
            "message": "Shipped successfully",
            "packing_list_id": packing_list.id,
            "packing_list_name": packing_list.name,
            "car_number": packing_list.car_number,
            "driver_name": packing_list.driver_name,
            "order_type": packing_list.order_type,
            "shipped_count": len(shipped_batches),
            "batch_serials": shipped_batches,
            "shipped_by": packing_list.shipped_by,
        }



    def get_by_serial(self, serial):
        if serial.startswith("ORD-1-"):
            jun_row = self.db.query(JobOrderAmericanBox).filter(
                JobOrderAmericanBox.serial_number == serial
            ).first()
            if not jun_row:
                raise HTTPException(status_code=404, detail="Item not found")
            data = {
                "id": jun_row.id,
                "quantity": jun_row.quantity,
                "number_of_outs": jun_row.number_of_outs,
                "job_order_id": jun_row.job_order_id,
                "status": jun_row.status,
                "serial_number": jun_row.serial_number,
                "american_box": AmericanBoxOut.model_validate(jun_row.american_box),
                "job_order": JobOrderPortalOut.model_validate(jun_row.job_order.order_portal, from_attributes=True) if jun_row.job_order and jun_row.job_order.order_portal else None,
                "client": ClientOut.model_validate(jun_row.job_order.clients[0], from_attributes=True) if jun_row.job_order and jun_row.job_order.clients else None
            }

        elif serial.startswith("ORD-2-"):
            jun_row = self.db.query(JobOrderSheetCarton).filter(
                JobOrderSheetCarton.serial_number == serial
            ).first()
            if not jun_row:
                raise HTTPException(status_code=404, detail="Item not found")
            data = {
                "id": jun_row.id,
                "quantity": jun_row.quantity,
                "number_of_outs": jun_row.number_of_outs,
                "job_order_id": jun_row.job_order_id,
                "status": jun_row.status,
                "serial_number": jun_row.serial_number,
                "sheet_carton": SheetCartonOut.model_validate(jun_row.sheet_carton),
                "job_order": JobOrderPortalOut.model_validate(jun_row.job_order.order_portal, from_attributes=True) if jun_row.job_order and jun_row.job_order.order_portal else None,
                "client": ClientOut.model_validate(jun_row.job_order.clients[0], from_attributes=True) if jun_row.job_order and jun_row.job_order.clients else None
            }

        elif serial.startswith("ORD-3-"):
            jun_row = self.db.query(JobOrderRolls).filter(
                JobOrderRolls.serial_number == serial
            ).first()
            if not jun_row:
                raise HTTPException(status_code=404, detail="Item not found")
            data = {
                "id": jun_row.id,
                "quantity": jun_row.quantity,
                # "number_of_outs": jun_row.number_of_outs,
                "job_order_id": jun_row.job_order_id,
                "status": jun_row.status,
                "serial_number": jun_row.serial_number,
                "roll": RollsOut.model_validate(jun_row.roll),
                "job_order": JobOrderPortalOut.model_validate(jun_row.job_order.order_portal, from_attributes=True) if jun_row.job_order and jun_row.job_order.order_portal else None,
                "client": ClientOut.model_validate(jun_row.job_order.clients[0], from_attributes=True) if jun_row.job_order and jun_row.job_order.clients else None
            }

        else:
            raise HTTPException(status_code=404, detail="Invalid serial")

        storage = None
        if isinstance(jun_row, JobOrderAmericanBox):
            storage = self.db.query(Storage).filter(Storage.job_order_american_box_id == jun_row.id).first()
        elif isinstance(jun_row, JobOrderSheetCarton):
            storage = self.db.query(Storage).filter(Storage.job_order_sheet_carton_id == jun_row.id).first()
        elif isinstance(jun_row, JobOrderRolls):
            storage = self.db.query(Storage).filter(Storage.job_order_rolls_id == jun_row.id).first()

        data["storage"] = StorageOut.model_validate(storage) if storage else None
        data["stored_at"] = storage.created_at if storage else None
        # data["qc"] = QCBase.model_validate(storage.qc) if storage and storage.qc else None
        data["qc"] = self.db.query(QC).filter(
            (QC.american_box_job_order_id == jun_row.id) if isinstance(jun_row, JobOrderAmericanBox) else
            (QC.sheet_carton_job_order_id == jun_row.id) if isinstance(jun_row, JobOrderSheetCarton) else
            (QC.rolls_job_order_id == jun_row.id) if isinstance(jun_row, JobOrderRolls) else None
        ).first()
        if data["qc"]:
            data["qc"] = QCBase.model_validate(data["qc"])
        else:
            data["qc"] = None
        data["shipped_at"] = getattr(jun_row, "shipped_at", None)


        if isinstance(jun_row, JobOrderAmericanBox):
            return JobOrderAmericanBoxDetailsOut.model_validate(data)
        elif isinstance(jun_row, JobOrderSheetCarton):
            return JobOrderSheetCartonDetailsOut.model_validate(data)
        else:
            return JobOrderRollsDetailsOut.model_validate(data)


    def get_by_packing_list_id(self, packing_list_id: int):
        packing_list = self.db.query(PackingList).filter(PackingList.id == packing_list_id).first()
        if not packing_list:
            raise HTTPException(status_code=404, detail="Packing list not found")

        items = self.db.query(PackingListItem).filter(
            PackingListItem.packing_list_id == packing_list_id
        ).all()
        if not items:
            raise HTTPException(status_code=404, detail="No items found for this packing list")

        storage_to_batches = {}
        for item in items:
            batch = self.db.query(StorageBatch).filter(StorageBatch.batch_serial == item.item_serial).first()
            if not batch:
                raise HTTPException(status_code=404, detail=f"Batch not found: {item.item_serial}")

            storage_id = batch.storage_id  
            if storage_id not in storage_to_batches:
                storage_to_batches[storage_id] = []
            storage_to_batches[storage_id].append(batch)

        responses = []
        for storage_id, batches in storage_to_batches.items():
            storage = self.db.query(Storage).filter(Storage.id == storage_id).first()
            if not storage:
                raise HTTPException(status_code=404, detail=f"Storage not found: {storage_id}")

            storage_response = self._build_storage_response(storage)

            data = storage_response.model_dump()
            data["batches"] = [StorageBatchOut.model_validate(b) for b in batches]
            storage_response = StorageResponse(**data)

            responses.append(storage_response)

        invoices = self.db.query(PackingListInvoice).filter(PackingListInvoice.packing_list_id == packing_list_id).all()
        return {
            "packing_list": {
                "id": packing_list.id,
                "name": packing_list.name,
                "description": packing_list.description,
                "car_number": packing_list.car_number,
                "driver_name": packing_list.driver_name,
                "order_type": packing_list.order_type,
                "shipped_by": packing_list.shipped_by,
                "number_of_orders": packing_list.number_of_orders,
                "created_at": packing_list.created_at
            },
            "items": responses,
            "invoices":invoices
        }

    def get_all_packing_lists(self):
        pl = self.db.query(PackingList).all()
        if not pl:
            raise HTTPException(status_code=404, detail="No Packing Lists Found!")
        return pl
    
    def get_all_packing_list_items(self):
        items = (
            self.db.query(PackingListItem)
            .all()
        )
        if not items:
            raise HTTPException(status_code=404, detail="No Packing Lists Items Found!")
        return items



    def get_packing_list_item(self, item_id: int):
        item = (
            self.db.query(PackingListItem)
            .filter(PackingListItem.id == item_id)
            .first()
        )

        if not item:
            raise HTTPException(status_code=404, detail="Packing list item not found")

        batch_serial = item.item_serial
        batch = self.db.query(StorageBatch).filter(StorageBatch.batch_serial == batch_serial).first()
        if not batch:
            raise HTTPException(status_code=404, detail=f"Batch not found: {batch_serial}")

        storage = self.db.query(Storage).filter(Storage.id == batch.storage_id).first()
        if not storage:
            raise HTTPException(status_code=404, detail=f"Storage not found for batch: {batch_serial}")

        storage_response = self._build_storage_response(storage)

        storage_response = StorageResponse(
            **storage_response.model_dump(),
            # batches=[StorageBatchOut.model_validate(batch)]
        )

        return storage_response

    def get_invoice_data(self, batches_serials: list[str]):
        invoice_batches = []

        batches = (
            self.db.query(PackingListItem)
            .filter(PackingListItem.item_serial.in_(batches_serials))
            .all()
        )

        if not batches:
            raise HTTPException(status_code=404, detail="No batches found")

        for batch in batches:
            batch_item = []

            if batch.type == "american_box":
                item = (
                    self.db.query(AmericanBox)
                    .filter(AmericanBox.id == batch.item_id)
                    .first()
                )

            elif batch.type == "sheet_carton":
                item = (
                    self.db.query(SheetCarton)
                    .filter(SheetCarton.id == batch.item_id)
                    .first()
                )

            elif batch.type == "rolls":
                item = (
                    self.db.query(Rolls)
                    .filter(Rolls.id == batch.item_id)
                    .first()
                )

            else:
                raise HTTPException(status_code=400, detail="Invalid item type")

            if not item:
                raise HTTPException(status_code=404, detail="Item not found")

            item_currency = (
                self.db.query(CurrencyAccount)
                .filter(CurrencyAccount.id == item.accounting_currency_account_id)
                .first()
            )
            client = self.db.query(ClientAccount).filter(ClientAccount.id == item.client_id).first()
            storage_batch = (
                self.db.query(StorageBatch)
                .filter(StorageBatch.batch_serial == batch.item_serial)
                .first()
            )

            if not storage_batch:
                raise HTTPException(
                    status_code=404,
                    detail=f"Storage batch not found for serial {batch.item_serial}"
                )

            total_amount = item.cost * storage_batch.quantity

            dimensions = None

            if batch.type == "american_box":
                dimensions = {
                    "carton_length": item.carton_length,
                    "carton_width": item.carton_width,
                    "carton_height": item.carton_height,
                    "tounge_dimension": item.tounge_dimension,
                }

            elif batch.type == "sheet_carton":
                dimensions = {
                    "sheet_length": item.sheet_length,
                    "sheet_width": item.sheet_width,
                }

            elif batch.type == "rolls":
                dimensions = {
                    "roll_width": item.roll_width,
                }


            batch_item.append({
                "item_id": item.id,
                "item_name": getattr(item, "item_name", None),
                "dimensions": dimensions,
                "client": {
                    "name": client.name if client else None,
                    "email": getattr(client, "email", None) if client else None,
                    "phone": getattr(client, "phone", None) if client else None,
                },
                "type": batch.type,
                "unit_cost": item.cost,
                "quantity": storage_batch.quantity,
                "total": total_amount
            })


            invoice_batches.append({
                "batch_id": batch.id,
                "batch_serial": batch.item_serial,
                "items": batch_item,
                "currency": item_currency.currency if item_currency else None,
                "batch_amount": total_amount
            })

        return invoice_batches

