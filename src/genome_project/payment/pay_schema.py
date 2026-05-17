from pydantic import BaseModel

class PaymentResponseSchema(BaseModel):

    message: str

    payment_completed: bool

    exam_unlocked: bool