import mysql.connector as Ms
import datetime
import credits as crd

# Write into sql
def connect_sql(query):
    connector_obj = Ms.connect(host=crd.host, user=crd.user, password=crd.password, database=crd.database)
    if connector_obj.is_connected():
        cursor_obj = connector_obj.cursor(dictionary=True)
        cursor_obj.execute(query)
        if query.strip().lower().split()[0] in ['select', 'show', 'desc', 'describe']:
            result = cursor_obj.fetchall()
            connector_obj.close()
            return result
        else:
            connector_obj.commit()
            connector_obj.close()
            return None
    else:
        message = "Connection Failed"
        return message

# Showig the contents
def show_from_sql():
    table_name = 'customers'
    query = "Select * from {} order by id".format(table_name)
    content = connect_sql(query)
    return content

# ADD CUSTOMER
def add_customer(user):
    now = datetime.datetime.now()
    formatted_date = now.strftime(r"%Y-%m-%d")
    values = {"name":user['name'], "phone":user['phone'], "email":user['email'], "date":formatted_date}
    table_name = 'customers'

    query1 = "Insert into {} (name, phone, email, date_modified) values('{}', '{}', '{}', '{}')".format(table_name, values['name'], values['phone'], values['email'], values['date'])
    connect_sql(query1)
    return values

# DELETE CUSTOMER
def delete_customer(id):
    table_name = 'customers'
    query = "delete from {} where id = '{}'".format(table_name, id)
    connect_sql(query)
    show_from_sql()
    return "Removed Successfully"

# EDIT USER
def edit_customer(values):
    table_name = "customers"
    query = "Update {} set name = '{}', phone = {}, email = '{}' where id = {}".format(table_name, values['name'], values['phone'], values['email'], values['id'])
    connect_sql(query)
    return values


# SEARCH USER
def search_customers_by_name(values):
    query = "Select * from {} where name like '{}%'".format(values['table'], values['name'])
    result = connect_sql(query)
    return result

def search_customers_by_id(values):
    query = "Select * from {} where id = {}".format(values['table'], values['id'])
    result = connect_sql(query)
    return result

def search_customers_by_email(values):
    query = "Select * from {} where email like '{}%'".format(values['table'], values['email'])
    result = connect_sql(query)
    return result



# SIGNIN
def signin_customer(values):
    password = values['password']
    value = search_customers_by_email(values)
    if value:
        if value[0]['password'] == password:
            increment_signin_count(values)
            return {'result': value[0], 'message': 'success', 'status': True}
        return {'status': False, 'message':'password_error'}
    else:
        return {'status': False, 'message': 'user_not_found'}

# SIGNUP 
def signup_customer(user):
    name = user['name']
    email = user['email']
    password = user['password']
    phone = user['phone']
    company_name = user['company_name']
    exisiting_user = search_customers_by_email(user)
    if not exisiting_user:
        query = "insert into users (name, email, phone, password, company) values('{}','{}','{}','{}','{}')".format(name, email, phone, password, company_name)
        connect_sql(query)
        return True
    return False

# SETUP
# def setup_database():
#     database_name = crd.database
#     query1 = "Create database if not exists {}".format(database_name)
#     connect_sql(query1)
#     query2 = "Use {}".format(database_name)
#     connect_sql(query2)
#     message = "MySql setup successfull"
#     return message

def setup_tables():
    query1 = "Create table if not exists customers(customer_id int auto_increment primary key, name varchar(75) not null, phone char(12) not null, email varchar(200) not null, date_modified date not null)"
    query2 = "Create table if not exists users(id int auto_increment primary key, name varchar(200) not null, email varchar(200) not null, phone char(12) not null, date_joined datetime default CURRENT_TIMESTAMP, company varchar(200), password char(200) not null, signin_count int default 0 not null, is_active bool default False)"
    query3 = "Create table if not exists expenses(id int auto_increment primary key, customer_id int not null, amount decimal(10,2) not null, description char(200), expense_date datetime default CURRENT_TIMESTAMP, Foreign key (customer_id) references customers(id) on update cascade)"
    query4 = "Create table if not exists revenue(id int auto_increment primary key, customer_id int not null, amount decimal(10,2) not null, description char(200), revenue_date datetime default CURRENT_TIMESTAMP, Foreign key (customer_id) references customers(id) on update cascade)"
    connect_sql(query1)
    connect_sql(query2)
    connect_sql(query3)
    connect_sql(query4)
    message = "MySql setup successfull"
    return message


def show_tables():
    query = "show tables"
    result = connect_sql(query)
    return result

def desc_table(tablename):
    query = "desc {}".format(tablename)
    result = connect_sql(query)
    return result


def signin_count(values):
    query = "select signin_count from {} where email = '{}'".format(values['table'], values['email'])
    result = connect_sql(query)
    return result

def increment_signin_count(values):
    query = "update {} set signin_count = signin_count + 1 where email like '{}'".format(values['table'], values['email'])
    result = connect_sql(query)
    return True

# Revenue
def get_all_revenue():
    query = "select * from revenue order by id desc"
    return connect_sql(query)

def add_revenue(values):
    query = "insert into revenue (customer_id, amount, description) values ({}, {}, '{}')".format(values['customer_id'], values['amount'], values['description'])
    connect_sql(query)
    return values

def search_revenue_by_id(values):
    query = "select * from revenue where id = {}".format(values['id'])
    return connect_sql(query)


def edit_revenue(values):
    query = "update revenue set customer_id = {}, amount = {}, description = '{}' where id = {}".format(values['customer_id'], values['amount'], values['description'], values['id'])
    connect_sql(query)
    return values

def delete_revenue(id):
    query = "delete from revenue where id = {}".format(id)
    connect_sql(query)
    return "Removed Successfully"

# Expense
def get_all_expenses():
    query = "select * from expenses order by id desc"
    return connect_sql(query)

def add_expense(values):
    query = "insert into expenses (customer_id, amount) values ({}, {})".format(values['customer_id'], values['amount'])
    connect_sql(query)
    return values

def search_expense_by_id(values):
    query = "select * from expenses where id = {}".format(values['id'])
    return connect_sql(query)

def search_expense_by_customer(values):
    query = "select * from expenses where customer_id = {}".format(values['customer_id'])
    return connect_sql(query)

def edit_expense(values):
    query = "update expenses set customer_id = {}, amount = {} where id = {}".format(values['customer_id'], values['amount'], values['id'])
    connect_sql(query)
    return values

def delete_expense(id):
    query = "delete from expenses where id = {}".format(id)
    connect_sql(query)
    return "Removed Successfully"

