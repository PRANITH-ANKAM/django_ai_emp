from django.shortcuts import get_object_or_404, render
from .models import Order, RefundRequest
# Create your views here.
from django.contrib.auth.decorators import login_required



@login_required
def orders_list(request):
    orders = Order.objects.filter(user=request.user)
    context = {
        'orders': orders,
    }
    return render(request, 'orders_list.html', context)



def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    #get refund gistory for this order
    refunds = RefundRequest.objects.filter(order=order)
    context = {
        'order' : order,
        'refunds' : refunds 
    }
    return render(request, "order_detail.html", context)
