from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from .model import Address, Gym, Member, Membership, Trainer, Salary, Equipment, Payment, Attendence, Personal_Training
from .database import get_session


app=FastAPI()


@app.post("/Address/")
def create_Address(address: Address, session: Session=Depends(get_session)):
  session.add(address)
  session.commit()
  session.refresh(address)
  return address

@app.get("/Address/")
def get_Address(session: Session=Depends(get_session)):
  address = session.exec(select(Address)).all()
  return address

@app.get("/Address/{address_id}")
def get_Address_by_id(address_id:int, session: Session=Depends(get_session)):
  address= session.get(Address, address_id)
  return address

@app.delete("/Address/{address_id}", status_code=204)
def delete_Address(address_id: int, session: Session=Depends(get_session)):
    address = session.get(Address, address_id)
    if not address:
        raise HTTPException(status_code=404, detail="Address not found")
    session.delete(address)
    session.commit()
    return {"detail": f"Address {address_id} deleted"}

# Delete all Address
@app.delete("/Address", status_code=204)
def delete_all_Address(session: Session=Depends(get_session)):
    address = session.exec(select(Address)).all()
    for address in address:
        session.delete(address)
    session.commit()
    return {"detail": "All Address deleted"}


@app.post("/Gym/")
def create_Gym(gym: Gym, session: Session=Depends(get_session)):
  session.add(gym)
  session.commit()
  session.refresh(gym)
  return gym

@app.get("/Gym/")
def get_Gym(session: Session=Depends(get_session)):
  gym = session.exec(select(Gym)).all()
  return gym

@app.get("/Gym/{gym_id}")
def get_Gym_by_id(gym_id:int, session: Session=Depends(get_session)):
  gym= session.get(Gym, gym_id)
  return gym

@app.delete("/Gym/{gym_id}", status_code=204)
def delete_Gym(gym_id: int, session: Session=Depends(get_session)):
    gym = session.get(Gym, gym_id)
    if not gym:
        raise HTTPException(status_code=404, detail="Gym not found")
    session.delete(gym)
    session.commit()
    return {"detail": f"Gym {gym_id} deleted"}

# Delete all Gym
@app.delete("/Gym", status_code=204)
def delete_all_Gym(session: Session=Depends(get_session)):
    gym = session.exec(select(Gym)).all()
    for gym in gym:
        session.delete(gym)
    session.commit()
    return {"detail": "All Gym deleted"}


@app.post("/Member/")
def create_Member(member: Member, session: Session=Depends(get_session)):
  session.add(member)
  session.commit()
  session.refresh(member)
  return member

@app.get("/Member/")
def get_Member(session: Session=Depends(get_session)):
  member = session.exec(select(Member)).all()
  return member

@app.get("/Member/{member_id}")
def get_Member_by_id(member_id:int, session: Session=Depends(get_session)):
  member= session.get(Member, member_id)
  return member

@app.delete("/Member/{member_id}", status_code=204)
def delete_Member(member_id: int, session: Session=Depends(get_session)):
    member = session.get(Member, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    session.delete(member)
    session.commit()
    return {"detail": f"Member {member_id} deleted"}

# Delete all Member
@app.delete("/Member", status_code=204)
def delete_all_Member(session: Session=Depends(get_session)):
    member = session.exec(select(Member)).all()
    for member in member:
        session.delete(member)
    session.commit()
    return {"detail": "All Member deleted"}


@app.post("/Membership/")
def create_Membership(membership: Membership, session: Session=Depends(get_session)):
  session.add(membership)
  session.commit()
  session.refresh(membership)
  return membership

@app.get("/Membership/")
def get_Membership(session: Session=Depends(get_session)):
  membership = session.exec(select(Membership)).all()
  return membership

@app.get("/Membership/{membership_id}")
def get_Membership_by_id(membership_id:int, session: Session=Depends(get_session)):
  membership= session.get(Membership, membership_id)
  return membership

@app.delete("/Membership/{membership_id}", status_code=204)
def delete_Membership(membership_id: int, session: Session=Depends(get_session)):
    membership = session.get(Membership, membership_id)
    if not membership:
        raise HTTPException(status_code=404, detail="Membership not found")
    session.delete(membership)
    session.commit()
    return {"detail": f"Membership {membership_id} deleted"}

# Delete all Membership
@app.delete("/Membership", status_code=204)
def delete_all_Membership(session: Session=Depends(get_session)):
    membership = session.exec(select(Membership)).all()
    for membership in membership:
        session.delete(membership)
    session.commit()
    return {"detail": "All Membership deleted"}


@app.post("/Trainer/")
def create_Trainer(trainer: Trainer, session: Session=Depends(get_session)):
  session.add(trainer)
  session.commit()
  session.refresh(trainer)
  return trainer

@app.get("/Trainer/")
def get_Trainer(session: Session=Depends(get_session)):
  trainer = session.exec(select(Trainer)).all()
  return trainer

@app.get("/Trainer/{trainer_id}")
def get_Trainer_by_id(trainer_id:int, session: Session=Depends(get_session)):
  trainer= session.get(Trainer, trainer_id)
  return trainer

@app.delete("/Trainer/{trainer_id}", status_code=204)
def delete_Trainer(trainer_id: int, session: Session=Depends(get_session)):
    trainer = session.get(Trainer, trainer_id)
    if not trainer:
        raise HTTPException(status_code=404, detail="Trainer not found")
    session.delete(trainer)
    session.commit()
    return {"detail": f"Trainer {trainer_id} deleted"}

# Delete all Trainer
@app.delete("/Trainer", status_code=204)
def delete_all_Trainer(session: Session=Depends(get_session)):
    trainer = session.exec(select(Trainer)).all()
    for trainer in trainer:
        session.delete(trainer)
    session.commit()
    return {"detail": "All Trainer deleted"}


@app.post("/Salary/")
def create_Salary(salary: Salary, session: Session=Depends(get_session)):
  session.add(salary)
  session.commit()
  session.refresh(salary)
  return salary

@app.get("/Salary/")
def get_Salary(session: Session=Depends(get_session)):
  salary = session.exec(select(Salary)).all()
  return salary

@app.get("/Salary/{salary_id}")
def get_Salary_by_id(salary_id:int, session: Session=Depends(get_session)):
  salary= session.get(Salary, salary_id)
  return salary

@app.delete("/Salary/{salary_id}", status_code=204)
def delete_Salary(salary_id: int, session: Session=Depends(get_session)):
    salary = session.get(Salary, salary_id)
    if not salary:
        raise HTTPException(status_code=404, detail="Salary not found")
    session.delete(salary)
    session.commit()
    return {"detail": f"Salary {salary_id} deleted"}

# Delete all Salary
@app.delete("/Salary", status_code=204)
def delete_all_Salary(session: Session=Depends(get_session)):
    salary = session.exec(select(Salary)).all()
    for salary in salary:
        session.delete(salary)
    session.commit()
    return {"detail": "All Salary deleted"}


@app.post("/Equipment/")
def create_Equipment(equipment: Equipment, session: Session=Depends(get_session)):
  session.add(equipment)
  session.commit()
  session.refresh(equipment)
  return equipment

@app.get("/Equipment/")
def get_Equipment(session: Session=Depends(get_session)):
  equipment = session.exec(select(Equipment)).all()
  return equipment

@app.get("/Equipment/{equipment_id}")
def get_Equipment_by_id(equipment_id:int, session: Session=Depends(get_session)):
  equipment= session.get(Equipment, equipment_id)
  return equipment

@app.delete("/Equipment/{equipment_id}", status_code=204)
def delete_Equipment(equipment_id: int, session: Session=Depends(get_session)):
    equipment = session.get(Equipment, equipment_id)
    if not equipment:
        raise HTTPException(status_code=404, detail="Equipment not found")
    session.delete(equipment)
    session.commit()
    return {"detail": f"Equipment {equipment_id} deleted"}

# Delete all Equipment
@app.delete("/Equipment", status_code=204)
def delete_all_Salary(session: Session=Depends(get_session)):
    equipment = session.exec(select(Equipment)).all()
    for equipment in equipment:
        session.delete(equipment)
    session.commit()
    return {"detail": "All Equipment deleted"}


@app.post("/Attendence/")
def create_Attendence(attendence: Attendence, session: Session=Depends(get_session)):
  session.add(attendence)
  session.commit()
  session.refresh(attendence)
  return attendence

@app.get("/Attendence/")
def get_Payment(session: Session=Depends(get_session)):
  attendence = session.exec(select(Attendence)).all()
  return attendence

@app.get("/Attendence/{attendence_id}")
def get_Attendence_by_id(attendence_id:int, session: Session=Depends(get_session)):
  attendence= session.get(Attendence, attendence_id)
  return attendence

@app.delete("/Attendence/{attendence_id}", status_code=204)
def delete_Attendence(attendence_id: int, session: Session=Depends(get_session)):
    attendence = session.get(Attendence, attendence_id)
    if not attendence:
        raise HTTPException(status_code=404, detail="Attendence not found")
    session.delete(attendence)
    session.commit()
    return {"detail": f"Attendence {attendence_id} deleted"}

# Delete all Attendence
@app.delete("/Attendence", status_code=204)
def delete_all_Attendence(session: Session=Depends(get_session)):
    attendence = session.exec(select(Attendence)).all()
    for attendence in attendence:
        session.delete(attendence)
    session.commit()
    return {"detail": "All Attendence deleted"}


@app.post("/Personal_Training/")
def create_Personal_Training(training: Personal_Training, session: Session=Depends(get_session)):
  session.add(training)
  session.commit()
  session.refresh(training)
  return training

@app.get("/Personal_Training/")
def get_Personal_Training(session: Session=Depends(get_session)):
  training = session.exec(select(Personal_Training)).all()
  return training

@app.get("/Personal_Training/{training_id}")
def get_Personal_Training_by_id(training_id:int, session: Session=Depends(get_session)):
  training= session.get(Personal_Training, training_id)
  return training

@app.delete("/Personal_Training/{training_id}", status_code=204)
def delete_Personal_Training(training_id: int, session: Session=Depends(get_session)):
    training = session.get(Personal_Training, training_id)
    if not training:
        raise HTTPException(status_code=404, detail="Personal_Training not found")
    session.delete(training)
    session.commit()
    return {"detail": f"Personal_Training {training_id} deleted"}

# Delete all Personal_Training
@app.delete("/Personal_Training", status_code=204)
def delete_all_Personal_Training(session: Session=Depends(get_session)):
    training = session.exec(select(Personal_Training)).all()
    for training in training:
        session.delete(training)
    session.commit()
    return {"detail": "All Personal_Training deleted"}


@app.post("/Payment/")
def create_Payment(payment: Payment, session: Session=Depends(get_session)):
  session.add(payment)
  session.commit()
  session.refresh(payment)
  return payment

@app.get("/Payment/")
def get_Payment(session: Session=Depends(get_session)):
  payment = session.exec(select(Payment)).all()
  return payment

@app.get("/Payment/{payment_id}")
def get_Payment_by_id(payment_id:int, session: Session=Depends(get_session)):
  payment= session.get(Payment, payment_id)
  return payment

@app.delete("/Payment/{payment_id}", status_code=204)
def delete_Payment(payment_id: int, session: Session=Depends(get_session)):
    payment = session.get(Payment, payment_id)
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    session.delete(payment)
    session.commit()
    return {"detail": f"Payment {payment_id} deleted"}

# Delete all Payment
@app.delete("/Payment", status_code=204)
def delete_all_Payment(session: Session=Depends(get_session)):
    payment = session.exec(select(Payment)).all()
    for payment in payment:
        session.delete(payment)
    session.commit()
    return {"detail": "All Payment deleted"}