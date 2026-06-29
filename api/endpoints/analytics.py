from fastapi import APIRouter

router=APIRouter()

router.get("/{short_id}")