# Database   
-  sqlite3
# API routes and documentation 
/User 
- model
   - user_id 
   - name
   - email
   - password
    # sub routes
      - POST /register - create user
      - POST /login - login user and return token

/Order
- model
  - order_id (string)
  - name (string)
  - status (string - pending , completed , cancelled)
  - created_at (date or string) 
  - user_id (foreign key from table User)
    # sub routes
    - POST create order
    - GET /id - get order by id
    - GET ?user_id =  - get all the orders for the user
    - /delete?id={{order_id}} - soft delete order , set status to cancelled and if its a subscription order then set the subscription status to inactive as well , call - /subscription/delete?order_id={{order_id}} && user_id={{user_id}} to set the subscription status to inactive


/Subscription
 - model
   - subscription_id (string)
   - name (string)
   - status (boolean)
   - created_at (date or string)
   - next_schedule_date (date)
   - user_id (foreign key from table)
   - order_id (foreign key from order table)
   # sub routes
 - POST create subscription
 - GET /id - get subscription by id
 - GET ?user_id = && status = 1 - get all the active subscription user
 - GET ?user_id = && status = 0 - get all the inactive subscription for the user
 - /delete?id={{subcription_id}} - soft delete active subscription , set status to 0
 - /delete?order_id={{order_id}} && user_id={{user_id}} - soft delete active subscription , set status to 0


