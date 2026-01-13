from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import require_api_key
from app.schemas.company import CompanyCreate, CompanyUpdate, CompanyOut, PaginatedCompanies
from app.crud.company import (
    create_company, get_company, update_company, delete_company, list_companies
)

router = APIRouter(prefix="/companies", tags=["companies"])


@router.post("", response_model=CompanyOut, dependencies=[Depends(require_api_key)])
def create(payload: CompanyCreate, db: Session = Depends(get_db)):
    return create_company(db, payload)


@router.get("/{company_id}", response_model=CompanyOut, dependencies=[Depends(require_api_key)])
def get(company_id: int, db: Session = Depends(get_db)):
    obj = get_company(db, company_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Company not found")
    return obj


@router.get("", response_model=PaginatedCompanies, dependencies=[Depends(require_api_key)])
def list_(
    db: Session = Depends(get_db),
    q: str | None = None,
    country: str | None = None,
    sector: str | None = None,
    is_active: bool | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    sort: str = Query(default="id", description="field or -field (e.g. name, -name)"),
):
    items, total = list_companies(db, q, country, sector, is_active, limit, offset, sort)
    return {"items": items, "total": total, "limit": limit, "offset": offset}


@router.patch("/{company_id}", response_model=CompanyOut, dependencies=[Depends(require_api_key)])
def patch(company_id: int, payload: CompanyUpdate, db: Session = Depends(get_db)):
    obj = get_company(db, company_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Company not found")
    return update_company(db, obj, payload)


@router.delete("/{company_id}", status_code=204, dependencies=[Depends(require_api_key)])
def delete(company_id: int, db: Session = Depends(get_db)):
    obj = get_company(db, company_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Company not found")
    delete_company(db, obj)
    return None
