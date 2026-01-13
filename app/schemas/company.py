from pydantic import BaseModel, Field


class CompanyCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    sector: str | None = Field(default=None, max_length=120)
    country: str = Field(min_length=2, max_length=80)
    employees: int | None = Field(default=None, ge=0)
    is_active: bool = True


class CompanyUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=200)
    sector: str | None = Field(default=None, max_length=120)
    country: str | None = Field(default=None, min_length=2, max_length=80)
    employees: int | None = Field(default=None, ge=0)
    is_active: bool | None = None


class CompanyOut(BaseModel):
    id: int
    name: str
    sector: str | None
    country: str
    employees: int | None
    is_active: bool

    class Config:
        from_attributes = True


class PaginatedCompanies(BaseModel):
    items: list[CompanyOut]
    total: int
    limit: int
    offset: int
