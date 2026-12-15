"""
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]

PLAYBOOK_PATH = (
    PROJECT_ROOT / "ansible" / "playbooks" / "deploy_app.yml"
)

ANSIBLE_CONFIG = (
    PROJECT_ROOT / "ansible" / "ansible.cfg"
)


def run_deployment():
    command = [
        "ansible-playbook",
        str(PLAYBOOK_PATH)
    ]

    result = subprocess.run(
        command,
        cwd=PROJECT_ROOT,
        env={
            **__import__("os").environ,
            "ANSIBLE_CONFIG": str(ANSIBLE_CONFIG)
        },
        capture_output=True,
        text=True,
        timeout=60
    )

    return {
        "success": result.returncode == 0,
        "return_code": result.returncode,
        "output": result.stdout,
        "error": result.stderr
    }
"""

"""
5. Mettre à jour le service Ansible
Pour que les erreurs de durée dépassée soient correctement gérées par la route, remplace le contenu de backend/app/services/ansible_service.py par cette version :
"""
import os
import subprocess
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]

PLAYBOOK_PATH = (
    PROJECT_ROOT / "ansible" / "playbooks" / "deploy_app.yml"
)

ANSIBLE_CONFIG = (
    PROJECT_ROOT / "ansible" / "ansible.cfg"
)


def run_deployment():
    command = [
        "ansible-playbook",
        str(PLAYBOOK_PATH)
    ]

    environment = os.environ.copy()
    environment["ANSIBLE_CONFIG"] = str(ANSIBLE_CONFIG)

    try:
        result = subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            env=environment,
            capture_output=True,
            text=True,
            timeout=60,
            check=False
        )
    except subprocess.TimeoutExpired as exc:
        raise TimeoutError("Ansible deployment exceeded 60 seconds") from exc

    return {
        "success": result.returncode == 0,
        "return_code": result.returncode,
        "output": result.stdout,
        "error": result.stderr
    }
