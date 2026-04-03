from django import forms

class ContactForm(forms.Form):
    full_name = forms.CharField(required=True)
    # mob = forms.IntegerField(required=True)
    email = forms.EmailField(required=True)
    message = forms.CharField(widget=forms.Textarea, required=True)
    
class RegistrationForm(forms.Form):
    full_name=forms.CharField(required=True)
    nickname=forms.CharField(required=True)
    placebirth=forms.CharField(required=True)
    DOB = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'})
    )
    nationality=forms.CharField(required=True)
    email=forms.EmailField(required=True)
    domicile=forms.CharField(required=True)
    gender = forms.ChoiceField(
        choices=[('Male','Male'),('Female','Female'),('Other','Other')],
        widget=forms.RadioSelect
    ) 
    cpdomicile=forms.CharField(required=True)
    marital = forms.ChoiceField(
    choices=[('Single','Single'),('Married','Married')],
    widget=forms.RadioSelect
    )
    time = forms.TimeField(
    widget=forms.TimeInput(attrs={'type': 'time'})
    )
    country=forms.CharField(required=True)
    post=forms.IntegerField(required=True)
    nationalid=forms.IntegerField(required=True)
    phone=forms.IntegerField(required=True)
    parmanent=forms.CharField( widget=forms.Textarea,required=True)
    city=forms.CharField(required=True)
    state=forms.CharField(required=True)
    zip=forms.CharField(required=True)
    trustee=forms.CharField(required=True)
    
    
class LoginForm(forms.Form):
    name=forms.CharField(required=True)
    email=forms.EmailField(required=True)
    mobile=forms.IntegerField(required=True)
    password=forms.CharField(widget=forms.PasswordInput)
 
 
 
 
    
class EnquiryForm(forms.Form):
    company_name = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Your Company Name',
                'class': 'form-control',
                'required': True
            }
        )
    )
    contact_person=forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                'placeholder':'Enter your contact number',
                'class':'form-control',
                'required':True
            }
        )
    )
    
    street_address= forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Your street address',
                'class': 'form-control',
                'required': True
            }
        )
    )
    street_address2nd = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Your street address line 2',
                'class': 'form-control',
                'required': True
            }
        )
    )
   
    region = forms.CharField(
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter Your region',
                'class': 'form-control',
                'required': True
            }
        )
    )
    
    pin_code=forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                'placeholder':'enter your pin code',
                'class':'form-control',
                'required':True
            }
        )
    )
    
    
    CITY_CHOICES = [
        ('delhi', 'Delhi'),
        ('mumbai', 'Mumbai'),
        ('kolkata', 'Kolkata'),
        ('chennai', 'Chennai')
    ]

    city = forms.ChoiceField(
        choices=CITY_CHOICES,
        widget=forms.Select(
            attrs={
                'class': 'form-control'
            }
        )
    )
    
    COUNTRY_CHOICES = [
        ('india', 'India'),
        ('austrelia', 'Austrelia'),
        ('new zeland', 'New Zeland'),
        ('russia', 'Russia'),
        ('china','China')
    ]

    country = forms.ChoiceField(
        choices=COUNTRY_CHOICES ,
        widget=forms.Select(
            attrs={
                'class': 'form-control'
            }
        )
    )
    
    phone=forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                'placeholder':'enter your mobile number',
                'class':'form-control',
                'required':True
            }
        )
    )
    
    email=forms.EmailField(
        widget=forms.EmailInput(
            attrs={
                'placeholder':'enter your email',
                'class':'form-control',
                'required':True
            }
        )
    )
    
    enquiry_details=forms.CharField(
        widget=forms.Textarea(
            attrs={
                'placeholder':'enter your enquiry details',
                'class':'form-control',
                'required':True,
                'style': 'width:97%px; height:150px'
            }
        )
    )