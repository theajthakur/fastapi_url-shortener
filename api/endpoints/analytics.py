from fastapi import APIRouter

router=APIRouter()

router.get("/")
def analytic_check():
    print("Works!")