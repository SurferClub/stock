
""" 
from django.contrib.auth.views import LoginView

class Login(LoginView):
    pass
"""
""" 
class Index(ListView):
    allow_empty = True
    model = user
    template_name = "auth/abstractuser_list.html"
    context_object_name = "user_list"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['now'] = datetime.datetime.now()
        context['user'] = self.request.user
        return context
 """
""" 
class UserDetail(DetailView):
    model = user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)   
        return context 
 """
 path("item/", formItem.as_view(),name="form"),

from django.forms import ModelForm 

class formItem(FormView):
    model = Item
    form_class = formitem
    template_name = "itemuser.html"

class formItem(FormView):
    model = Item

