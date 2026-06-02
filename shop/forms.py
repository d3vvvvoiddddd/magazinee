from django import forms
from django.contrib.auth.models import User
from .models import Order

class OrderCreateForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'city']
        widgets = {
            'first_name': forms.TextInput(attrs={'placeholder': 'Имя', 'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Фамилия', 'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Телефон', 'class': 'form-input'}),
            'address': forms.TextInput(attrs={'placeholder': 'Адрес доставки', 'class': 'form-input'}),
            'city': forms.TextInput(attrs={'placeholder': 'Город', 'class': 'form-input'}),
        }


class UserRegisterForm(forms.ModelForm):
    username = forms.CharField(label='Логин', max_length=150, widget=forms.TextInput(attrs={'placeholder': 'Логин', 'class': 'form-input'}))
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'placeholder': 'Email', 'class': 'form-input'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Пароль', 'class': 'form-input'}))
    password_confirm = forms.CharField(label='Подтвердите пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Подтвердите пароль', 'class': 'form-input'}))

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Пользователь с таким именем уже существует.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Этот адрес электронной почты уже зарегистрирован.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Пароли не совпадают.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user


from django.contrib.auth.forms import AuthenticationForm

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='Логин', widget=forms.TextInput(attrs={'placeholder': 'Введите ваш логин', 'class': 'form-input'}))
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput(attrs={'placeholder': 'Введите ваш пароль', 'class': 'form-input'}))

