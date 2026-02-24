from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal


@dataclass
class Role:
    role_id: int
    name: str
    
@dataclass
class AccountType:
    account_type_id: int
    name: str


@dataclass
class Account:
    account_id: int
    account_number: int
    account_type_id: int
    branch_id: int
    currency_code: str
    balance: Decimal
    status: str
    opened_at: datetime
    closed_at: datetime


@dataclass
class Customer:
    first_name: str
    last_name: str
    date_of_birth: date
    national_id: str
    phone_number: str
    email: str
    address: str
    status: str
    created_at: datetime
    updated_at: datetime


@dataclass
class AuditLog:
    audit_log_id: int
    actor_employee_id: int
    action: str
    entity: str
    entity_id: str
    old_value: str
    new_value: str
    ip_address: str
    created_at: datetime


@dataclass
class Employee:
    employee_id: int
    first_name: str
    last_name: str
    username: str
    password_hash: str
    role_id: int
    branch_id: int
    status: str
    created_at: datetime
    last_login_at: datetime


@dataclass
class Transaction:
    transaction_id: int
    transaction_reference: str
    transaction_type: str
    channel: str
    narration: str
    status: str
    initiated_by: int
    created_at: datetime
    posted_at: datetime


@dataclass
class LedgerEntry:
    ledger_entry_id: int
    ledger_transaction_id: int
    account_id: int
    direction: str
    amount: Decimal
    currency_code: str
    running_balance: Decimal
    value_date: datetime
    created_at: datetime


@dataclass
class Transfer:
    transfer_id: int
    transaction_id: int
    from_account_id: int
    to_account_id: int
    beneficiary_account_id: int
    amount: Decimal
    fees: Decimal
    status: str
    created_at: datetime


@dataclass
class CustomerAccount:
    customer_id: int
    account_id: int
    role: str
    is_primary: bool
    start_date: datetime
    end_date: datetime


@dataclass
class Beneficiary:
    beneficiary_id: int
    customer_id: int
    name: str
    bank_name: str
    bank_code: str
    account_number: str
    verified_at: datetime
    created_at: datetime


@dataclass
class Branch:
    branch_id: int
    name: str
    branch_code: str
    address: str
    created_at: datetime
