user_account = True
email_verified = False
can_login = user_account and email_verified

email = 'g@example.com'
user_age = 17

is_email_vaild = '@' in email
is_age_valid = 18 >= user_age
can_login_final = user_account and email_verified and is_email_vaild and is_age_valid

print(can_login)
print(is_age_valid)
print(can_login_final and is_email_vaild and is_age_valid and can_login)
print(user_account == True)