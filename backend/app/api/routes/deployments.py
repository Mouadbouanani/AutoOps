from fastapi import APIRouter, HTTPException, status

from backend.app.schemas.deployment import DeploymentResponse
from backend.app.services.ansible_service import run_deployment

router = APIRouter(
    prefix="/api/deployments",
    tags=["Deployments"]
)


@router.post(
    "/",
    response_model=DeploymentResponse
)
def deploy_application():
    try:
        result = run_deployment()
    except TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="Deployment timed out"
        )
    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="Ansible executable or playbook not found"
        )

    if not result["success"]:
        raise HTTPException(
            status_code=500,
            detail={
                "message": "Deployment failed",
                "output": result["output"],
                "error": result["error"]
            }
        )

    return result
