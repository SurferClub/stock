from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from .views import (Loggin,Login,Logout, DetailItem,
                    ItemCreate,ItemDetail,ItemList,DeleteAll, ContadorView)

app_name = 'inventario'
urlpatterns = [
    # ex: /polls/
    path("" , Loggin.as_view(), name="login"),
   # path("users/", Index.as_view(), name="index"),
   # path("detail/<int:pk>/", UserDetail.as_view(),name="detail-user"),
    path("login/", Login.as_view(),name="login-user"),
    path("logout/", Logout.as_view() ,name="logout-view"),
    
    path("create/", ItemCreate.as_view(), name="create"),
    path("contador/<uuid:pk>/", ContadorView.as_view(), name="contador"),

    path("detail2/<uuid:pk>/", DetailItem.as_view(), name="detail2"),
    path("detail/<uuid:pk>/", ItemDetail.as_view(), name="detail"),
    path("list/items/", ItemList.as_view(), name="list-items"),


    path("delete/items/", DeleteAll.as_view(), name="delete"),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)