# forms.py

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length

# Register Form
class RegisterForm(FlaskForm):
    email = StringField('Email', 
        validators=[InputRequired(), Email(), Length(max=50)],
        description="Your school email address"
    )
    password = PasswordField('Password', validators=[InputRequired(), Length(min=4)])
    submit = SubmitField('Register')

    password = PasswordField(
        'Password',
        validators=[InputRequired(), Length(min=4)]
    )

    submit = SubmitField('Register')

# Login Form
class LoginForm(FlaskForm):
    email = StringField(
        'Email',
        validators=[InputRequired(), Email()]
    )

    password = PasswordField(
        'Password',
        validators=[InputRequired()]
    )

    submit = SubmitField('Login')

# ================= TRY IT =================

if __name__ == "__main__":

    # Create Register Form object
    form = RegisterForm()

    print("Register Form Fields:")
    print(form.email)
    print(form.password)
    print(form.submit)