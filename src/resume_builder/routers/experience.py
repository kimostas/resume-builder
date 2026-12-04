from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Experience, User
from ..schemas import ExperienceCreate, ExperienceUpdate, ExperienceRead
from ..dependencies import get_current_user

router = APIRouter(prefix="/experiences", tags=["experiences"])


def _get_own_experience_or_404(exp_id: int, user: User, db: Session) -> Experience:
    exp = db.query(Experience).filter(Experience.id == exp_id).first()
    if exp is None:
        raise HTTPException(status_code=404, detail="Experience not found")
    if exp.owner_id != user.id:
        raise HTTPException(status_code=403, detail="Not your experience")
    return exp


@router.post("/", response_model=ExperienceRead, status_code=201)
def create_experience(
    payload: ExperienceCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    exp = Experience(**payload.model_dump(), owner_id=current_user.id)
    db.add(exp)
    db.commit()
    db.refresh(exp)
    return exp


@router.get("/", response_model=list[ExperienceRead])
def list_experiences(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Experience).filter(Experience.owner_id == current_user.id).all()


@router.get("/{exp_id}", response_model=ExperienceRead)
def get_experience(
    exp_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return _get_own_experience_or_404(exp_id, current_user, db)


@router.patch("/{exp_id}", response_model=ExperienceRead)
def update_experience(
    exp_id: int,
    payload: ExperienceUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    exp = _get_own_experience_or_404(exp_id, current_user, db)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(exp, field, value)
    db.commit()
    db.refresh(exp)
    return exp


@router.delete("/{exp_id}", status_code=204)
def delete_experience(
    exp_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    exp = _get_own_experience_or_404(exp_id, current_user, db)
    db.delete(exp)
    db.commit()