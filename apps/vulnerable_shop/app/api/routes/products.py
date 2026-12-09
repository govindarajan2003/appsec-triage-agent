from typing import Annotated
from fastapi import APIRouter, Path, HTTPException, status
from app.services.products import list_products, get_product_by_id


router = APIRouter(prefix="/products", tags=["products"])

@router.get("")
def get_all_products() -> list[dict]:
    return list_products()

@router.get("/{product_id}")
def get_single_product(product_id: Annotated[int, Path(gt=0)]) -> dict[str, str|int] :
    product = get_product_by_id(product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with id {product_id} not found"
        )
    return product
    
