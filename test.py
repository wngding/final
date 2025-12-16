from models import User

u = User()
u.password = 'admin1'
print('hash =', u.password_hash)
print('verify(admin1) =', u.verify_password('admin1'))
print('verify(wrong)  =', u.verify_password('wrong'))