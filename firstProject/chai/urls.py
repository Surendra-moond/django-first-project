
from django.urls import path
from . import views
urlpatterns = [ 
    path('',views.all_chai, name = 'all_chai'),
    path('order',views.orders, name = 'now_order'),
    path('<int:chai_id>' , views.chai_details , name = 'chai_detail'),
    path('chai_stores' , views.chai_stores , name = 'chai_store')
]