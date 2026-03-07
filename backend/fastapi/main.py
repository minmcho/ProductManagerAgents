from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from datetime import datetime
import uuid

app = FastAPI(
    title="Product Manager Agent Platform - Backend",
    description="Backend services for Product Manager Agents specializing in biomedical, genomics, clinical and health applications",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class Product(BaseModel):
    id: str
    name: str
    description: str
    category: str
    created_at: datetime
    updated_at: datetime
    status: str

class Compliance(BaseModel):
    id: str
    regulation_type: str
    jurisdiction: str
    status: str
    last_reviewed: datetime
    requirements: List[str]

class BiomedicalData(BaseModel):
    id: str
    patient_id: str
    data_type: str
    data_value: dict
    timestamp: datetime
    source: str

class ProductCreate(BaseModel):
    name: str
    description: str
    category: str
    status: str = "active"

class ComplianceCreate(BaseModel):
    regulation_type: str
    jurisdiction: str
    requirements: List[str]

class BiomedicalDataCreate(BaseModel):
    patient_id: str
    data_type: str
    data_value: dict
    source: str

# In-memory storage (replace with database in production)
products_db: List[Product] = []
compliance_db: List[Compliance] = []
biomedical_data_db: List[BiomedicalData] = []

@app.get("/")
async def root():
    return {"message": "Welcome to Product Manager Agent Platform Backend"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

# Product endpoints
@app.post("/products/", response_model=Product)
async def create_product(product: ProductCreate):
    product_obj = Product(
        id=str(uuid.uuid4()),
        name=product.name,
        description=product.description,
        category=product.category,
        status=product.status,
        created_at=datetime.now(),
        updated_at=datetime.now()
    )
    products_db.append(product_obj)
    return product_obj

@app.get("/products/", response_model=List[Product])
async def get_products(skip: int = 0, limit: int = 100):
    return products_db[skip:skip+limit]

@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: str):
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.put("/products/{product_id}", response_model=Product)
async def update_product(product_id: str, product_update: ProductCreate):
    for i, product in enumerate(products_db):
        if product.id == product_id:
            updated_product = Product(
                id=product.id,
                name=product_update.name,
                description=product_update.description,
                category=product_update.category,
                status=product_update.status,
                created_at=product.created_at,
                updated_at=datetime.now()
            )
            products_db[i] = updated_product
            return updated_product
    raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{product_id}")
async def delete_product(product_id: str):
    for i, product in enumerate(products_db):
        if product.id == product_id:
            del products_db[i]
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")

# Compliance endpoints
@app.post("/compliance/", response_model=Compliance)
async def create_compliance(compliance: ComplianceCreate):
    compliance_obj = Compliance(
        id=str(uuid.uuid4()),
        regulation_type=compliance.regulation_type,
        jurisdiction=compliance.jurisdiction,
        status="pending",
        last_reviewed=datetime.now(),
        requirements=compliance.requirements
    )
    compliance_db.append(compliance_obj)
    return compliance_obj

@app.get("/compliance/", response_model=List[Compliance])
async def get_compliance_records(skip: int = 0, limit: int = 100):
    return compliance_db[skip:skip+limit]

@app.get("/compliance/{compliance_id}", response_model=Compliance)
async def get_compliance_record(compliance_id: str):
    for record in compliance_db:
        if record.id == compliance_id:
            return record
    raise HTTPException(status_code=404, detail="Compliance record not found")

# Biomedical data endpoints
@app.post("/biomedical-data/", response_model=BiomedicalData)
async def create_biomedical_data(data: BiomedicalDataCreate):
    data_obj = BiomedicalData(
        id=str(uuid.uuid4()),
        patient_id=data.patient_id,
        data_type=data.data_type,
        data_value=data.data_value,
        timestamp=datetime.now(),
        source=data.source
    )
    biomedical_data_db.append(data_obj)
    return data_obj

@app.get("/biomedical-data/", response_model=List[BiomedicalData])
async def get_biomedical_data(skip: int = 0, limit: int = 100):
    return biomedical_data_db[skip:skip+limit]

@app.get("/biomedical-data/{data_id}", response_model=BiomedicalData)
async def get_biomedical_datum(data_id: str):
    for datum in biomedical_data_db:
        if datum.id == data_id:
            return datum
    raise HTTPException(status_code=404, detail="Biomedical data not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)