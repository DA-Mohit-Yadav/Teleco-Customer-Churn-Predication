from typing import Literal, Annotated
from datetime import date

from pydantic import BaseModel, Field

class Data(BaseModel):

    gender: Annotated[
        Literal["Male", "Female"],
        Field(description="Customer gender")
    ]

    SeniorCitizen: Annotated[
        Literal["Yes", "No"],
        Field(description="Is customer a senior citizen?")
    ]

    Partner: Annotated[
        Literal["Yes", "No"],
        Field(description="Has partner")
    ]

    Dependents: Annotated[
        Literal["Yes", "No"],
        Field(description="Has dependents")
    ]

    PhoneService: Annotated[
        Literal["Yes", "No"],
        Field(description="Has phone service")
    ]

    MultipleLines: Annotated[
        Literal["Yes", "No", "No phone service"],
        Field(description="Multiple lines status")
    ]

    InternetService: Annotated[
        Literal["DSL", "Fiber optic", "No"],
        Field(description="Internet service type")
    ]

    OnlineSecurity: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Online security add-on")
    ]

    OnlineBackup: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Online backup add-on")
    ]

    DeviceProtection: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Device protection")
    ]

    TechSupport: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Tech support")
    ]

    StreamingTV: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Streaming TV")
    ]

    StreamingMovies: Annotated[
        Literal["Yes", "No", "No internet service"],
        Field(description="Streaming Movies")
    ]

    Contract: Annotated[
        Literal["Month-to-month", "One year", "Two year"],
        Field(description="Contract type")
    ]

    PaperlessBilling: Annotated[
        Literal["Yes", "No"],
        Field(description="Paperless billing")
    ]

    PaymentMethod: Annotated[
        Literal[
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ],
        Field(description="Payment method")
    ]

    MonthlyCharges: Annotated[
        float,
        Field(description="Monthly charges")
    ]

    join_date: Annotated[
        date,
        Field(description="Customer join date (YYYY-MM-DD)")
    ]

