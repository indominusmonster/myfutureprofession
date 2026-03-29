from django import forms

class CreateOrderForm(forms.Form):
    first_name=forms.CharField()
    last_name=forms.CharField()
    phone_number=forms.CharField()
    requires_delivery=forms.ChoiceField(
        choices=[('0',False),('1',True)],
    )
    delivery_address=forms.CharField(required=False)
    payment_on_get=forms.ChoiceField(
        choices=[('0',False),('1',True)],
    )
    
    # first_name=forms.CharField(
    #     widget=forms.TextInput(
    #         attrs={
    #             'class':'form-control',
    #             'placeholder':'введите ваше имя'
    #         }
    #     )
    # )

    # first_name=forms.CharField(
    #     widget=forms.TextInput(
    #         attrs={
    #             'class':'form-control',
    #             'placeholder':'введите вашу фамилию'
    #         }
    #     )
    # )
    
    # phone_number=forms.CharField(
    #     widget=forms.TextInput(
    #         attrs={
    #             'class':'form-control',
    #             'placeholder':'Номер телефона'
    #         }
    #     )
    # )
    # requires_delivery=forms.ChoiseField(
    #     widgets=forms.RadioSelect(),
    #     choises=[('0',False),('1',True)],
    #     initial=0
    # )
    # delivery_address=forms.CharField(
    #     widget=forms.TextArea(
    #         attrs={
    #             'class': 'form-controls',
    #             'id': 'delivery-address',
    #             'rows':2,
    #             'placeholder':'Ведите адресс доставки'
    #         }
    #     )
    # )
    # payment_on_get=forms.ChoiseField(
    #     widgets=forms.RadioSelect(),
    #     choises=[('0',False),('1',True)],
    #     initial='card'
    # )