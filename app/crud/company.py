from sqlalchemy.orm import Session
from sqlalchemy import select, func, asc, desc
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


def create_company(db: Session, payload: CompanyCreate) -> Company:
    obj = Company(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def get_company(db: Session, company_id: int) -> Company | None:
    return db.get(Company, company_id)


def update_company(db: Session, obj: Company, payload: CompanyUpdate) -> Company:
    data = payload.model_dump(exclude_unset=True)
    for k, v in data.items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


def delete_company(db: Session, obj: Company) -> None:
    db.delete(obj)
    db.commit()


def list_companies(
    db: Session,
    q: str | None,
    country: str | None,
    sector: str | None,
    is_active: bool | None,
    limit: int,
    offset: int,
    sort: str,
) -> tuple[list[Company], int]:
    stmt = select(Company)
    count_stmt = select(func.count()).select_from(Company)

    def apply_filters(s):
        if q:
            s = s.where(Company.name.ilike(f"%{q}%"))
        if country:
            s = s.where(Company.country == country)
        if sector:
            s = s.where(Company.sector == sector)
        if is_active is not None:
            s = s.where(Company.is_active == is_active)
        return s

    stmt = apply_filters(stmt)
    count_stmt = apply_filters(count_stmt)

    if sort.startswith("-"):
        field = sort[1:]
        ordering = desc(getattr(Company, field, Company.id))
    else:
        field = sort
        ordering = asc(getattr(Company, field, Company.id))

    stmt = stmt.order_by(ordering).limit(limit).offset(offset)

    total = db.execute(count_stmt).scalar_one()
    items = db.execute(stmt).scalars().all()
    return items, total
