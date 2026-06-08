from django import forms
from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
from .models import Task

class TaskForm(ModelForm):
    class Meta:
        # Merelasikan form dengan model Task
        model = Task
        fields = ['icon', 'title', 'description', 'status', 'due_date']
        labels = {
            'title': _('Judul'),
            'description': _('Deskripsi'),
            'status': _('Status'),
            'icon': _('Ikon'),
            'due_date': _('Waktu Dikerjakan')
        }
        
        error_messages = {
            'title': {
                'required': _("Judul harus diisi."),
            },
            'description': {
                'required': _("Deskripsi harus diisi."),
            },
            'due_date': {
                'required': _("Waktu dikerjakan harus dipilih."),
            }
        }
        widgets = {
            'icon': forms.RadioSelect(attrs={'class': 'is-hidden icon-radio'}),
            'due_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={
                    'type': 'datetime-local', 
                    'class': 'input',
                    'onclick': 'this.showPicker()'
                }
            )
        }

    def __init__(self, *args, **kwargs):
        super(TaskForm, self).__init__(*args, **kwargs)
        self.fields['due_date'].required = True

class LoginForm(forms.Form):
    username = forms.CharField(
        label=_('Username'),
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masukkan username Anda'
        })
    )
    password = forms.CharField(
        label=_('Password'),
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Masukkan password Anda'
        })
    )