from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, RadioField
from wtforms.validators import DataRequired, Length, Email, EqualTo, Regexp, ValidationError
from Prototype.models import Users

class registrationForm(FlaskForm):
    firstName = StringField('First Name', validators=[DataRequired('Please enter your first name'), Length(min=3, max=50)])
    surname = StringField('Last Name', validators=[DataRequired('Please enter your last name'), Length(min=3, max=50)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Regexp('^.{6,20}$', message='Your password needs to be longer than 6 characters')])
    passwordVerify = PasswordField('Confirm Your Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    submit = SubmitField('Sign Up')

    def validate_email(self, Email):
        mail = Users.query.filter_by(Email=Email.data).first()
        if mail:
            raise ValidationError('Sorry, this email is already being used')

class loginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    otp_secret = PasswordField('Token', validators=[DataRequired()])
    useremail=StringField('Please Leave Blank *', validators=[Regexp('^$',message="Please hover over textbox for more information")])
    submit = SubmitField('Login')

class Mewngofnodi(FlaskForm):
    email = StringField('電子郵件', validators=[DataRequired('請輸入您的電子郵件'), Email('請輸入有效的電子郵件地址')])
    password = PasswordField('密碼', validators=[DataRequired('請輸入您的密碼')])
    otp_secret = PasswordField('驗證碼 (Token)', validators=[DataRequired('請輸入一次性驗證碼')])
    useremail=StringField('請留空 *', validators=[Regexp('^$',message="請將滑鼠移至下方說明文字以查看更多資訊")])
    submit = SubmitField('登入')

class SubmitVoteForm(FlaskForm):
    chosenParty = RadioField('Label')
    submit = SubmitField('Submit Vote')

class Cofrestrwch(FlaskForm):
    firstName = StringField('名字', validators=[DataRequired('請輸入您的名字'), Length(min=3, max=50, message='名字長度需介於 3 至 50 個字元之間')])
    surname = StringField('姓氏', validators=[DataRequired('請輸入您的姓氏'), Length(min=3, max=50, message='姓氏長度需介於 3 至 50 個字元之間')])
    email = StringField('電子郵件', validators=[DataRequired('請輸入您的電子郵件'), Email('請輸入有效的電子郵件地址')])
    password = PasswordField('密碼', validators=[DataRequired('請輸入密碼'), Regexp('^.{6,20}$', message='密碼長度必須介於 6 至 20 個字元之間')])
    passwordVerify = PasswordField('確認密碼', validators=[DataRequired('請再次輸入密碼'), EqualTo('password', message='兩次輸入的密碼必須一致')])
    submit = SubmitField('註冊')

    def validate_email(self, Email):
        mail = Users.query.filter_by(Email=Email.data).first()
        if mail:
            raise ValidationError("抱歉，此電子郵件已被註冊使用")

class Pleidleisio(FlaskForm):
    chosenParty = RadioField('選項')
    submit = SubmitField('提交投票')
