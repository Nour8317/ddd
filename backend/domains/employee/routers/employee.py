from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from core.jwt_handler import get_current_admin, get_current_user
from domains.employee.models.department import Department
from domains.employee.models.employee import Employee
from domains.employee.models.employee_department import EmployeeDepartment
from domains.employee.models.router_access import RouterAccess
from domains.employee.schemas.department import AVAILABLE_RESOURCES
from domains.employee.services.employee_service import EmployeeService
from domains.employee.schemas.employee import EmployeeCreate, ManagerCreate, EmployeeOut
from domains.employee.schemas.auth import LoginRequest, TokenResponse
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter()


@router.get("/get-all-employees")
def get_all(db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return EmployeeService(db).get_all_employees(current_admin)

@router.get("/me/resources")
def get_my_resources(
    current_user: Employee = Depends(get_current_user),  
    db: Session = Depends(get_db)
):
    employee = db.query(Employee).filter(Employee.id == current_user.id).first()  
    
    if employee.role == "admin":
        return {"resources": AVAILABLE_RESOURCES}
    
    departments = db.query(Department).join(
        EmployeeDepartment,
        Department.id == EmployeeDepartment.department_id
    ).filter(
        EmployeeDepartment.employee_id == employee.id
    ).all()
    
    resources = set()
    for department in departments:
        router_accesses = db.query(RouterAccess).filter(
            RouterAccess.department_id == department.id
        ).all()
        
        for access in router_accesses:
            resources.add(access.resource_name)
    
    return {"resources": list(resources)}

@router.post("/register-admin", response_model=TokenResponse)
def register_admin(data: EmployeeCreate, db: Session = Depends(get_db)):
    return EmployeeService(db).register_admin(data)


@router.post("/register-manager", response_model=TokenResponse)
def register_manager(
    data: ManagerCreate,
    db: Session = Depends(get_db),
    current_admin=Depends(get_current_admin)
):
    return EmployeeService(db).register_manager(data, current_admin)

@router.put("/update-manager/{manager_id}", response_model=EmployeeOut)
def update_manager(manager_id: int, data: ManagerCreate, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return EmployeeService(db).update_manager(manager_id, data, current_admin)


@router.post("/login/swagger")
def login_swagger(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return EmployeeService(db).login_form(form_data.username, form_data.password)

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return EmployeeService(db).login(data.email, data.password)


@router.delete("/delete/{employee_id}")
def delete_employee(employee_id: int, db: Session = Depends(get_db), current_admin=Depends(get_current_admin)):
    return EmployeeService(db).delete_employee(employee_id)
