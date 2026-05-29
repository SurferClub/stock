from django.shortcuts import render

# Create your views here.

from django.contrib.auth import views, forms , get_user_model , authenticate, login
from django.views.generic import FormView,   ListView, CreateView,DeleteView,DetailView, DeleteView

from django.views.generic.edit import FormMixin

from django.http import HttpResponse, HttpResponseRedirect
from django.apps import apps
from django.urls import reverse, reverse_lazy
from django.shortcuts import get_object_or_404, get_list_or_404

from inventario.models import Item, Contador
import datetime
user = get_user_model()

class Loggin(FormView):
    form_class = forms.BaseUserCreationForm
    template_name="auth/register.html"

    def get(self, request,*args,**kwargs):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})
    
    def form_valid(self, form):
        return form

    def post(self, request, *args, **kwargs):
        form =  self.form_valid(self.get_form())
        if form['username'] and form['password1']:
            user.objects.create_user(
            username= form['username'].value(),
            password= form['password1'].value()
            )
            return HttpResponseRedirect('/login/')

from django.contrib.auth import login, authenticate

class Login(FormView):
    form_class = forms.AuthenticationForm
    template_name = "auth/login.html"

    def form_valid(self, form):
        login(self.request, form.get_user())
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("inventario:create")

from django.contrib.auth.views import LogoutView 

class Logout(LogoutView):
    pass


from inventario.forms.input import InputFormSearch , ContadorForm, ItemForm

class ItemCreate(CreateView):
    form_class = ItemForm
    template_name = "inventario/item_form.html"

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs
    
    def form_valid(self, form):
        form.instance.user_id = self.request.user
        return super().form_valid(form)
    


from django.views.generic.detail import SingleObjectMixin

class ContadorView(CreateView):
    form_class = ContadorForm
    model = Contador
    success_url = '/list/items/'

    def post(self, request, *args, **kwargs):
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.key = self.get_object(queryset=Item.objects.all())
        return super().form_valid(form)
       
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["items"] = self.get_object(queryset=Item.objects.all())
        return context  

from django.views.generic.base import View
from django.forms import formset_factory

class DetailItem(View):
    def get(self, request, *args, **kwargs):
        view = ItemDetail.as_view()
        return view(request, *args, **kwargs)
    
    def post(self, request, *args, **kwargs):
        form = FormCreate(request.POST, prefix="detail-count")
        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/list/items/")
        else:
            print(form)
            return HttpResponseRedirect("/list/items/")

from inventario.forms.input import ContadorForm
from django.db.models import F

class ItemDetail(FormMixin, SingleObjectMixin, View):
    model = Item
    form_class = ContadorForm

    def get_success_url(self):
        return reverse("inventario:detail", kwargs = {"pk":self.object.pk})

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        context = self.get_context_data(object=self.object)
        context["object"] = self.object 
        return render(request, template_name="inventario/item_detail.html", context = context)

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = self.get_form()
        if form.is_valid():
            return self.form_valid(form)
        else:
            return self.form_invalid(form)

    def form_valid(self, form):
        obj = self.object
        obj.contador_set.update(total = F("total") + form.instance.total)
        return super().form_valid(form)

class ItemList(ListView):
    model = Item

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context

from django.views.generic.list import BaseListView

class DeleteAll(BaseListView):
    def get(self, request, *args, **kwargs):
        self.object_list = self.get_queryset()
        allow_empty = self.get_allow_empty()
        return HttpResponseRedirect("/list/items/")

    def get_queryset(self):
        return Item.objects.all().delete()

