from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from myapp.forms import ItemForm
from .models import Item


def index(request):
    item_list = Item.objects.all()

    context = {
        'item_list': item_list
    }

    return render(request, 'myapp/index.html', context)


def detail(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    return render(request, 'myapp/detail.html', {'item': item})


def item(request):
    item_list = Item.objects.all()
    return render(request, 'myapp/index.html', {'item_list': item_list})

@login_required
def create_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save()
            return redirect('myapp:detail', item_id=item.pk)
        context={ 
                 'form': form
                 }
    else:
        form = ItemForm()

    return render(request, 'myapp/item-form.html', {'form': form, 'is_update': False})
@login_required
def update_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        form = ItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('myapp:detail', item_id=item.pk)
    else:
        form = ItemForm(instance=item)

    return render(request, 'myapp/item-form.html', {'form': form, 'is_update': True})

@login_required
def delete_item(request, item_id):
    item = get_object_or_404(Item, id=item_id)

    if request.method == 'POST':
        item.delete()
        return redirect('myapp:index')

    return render(request, 'myapp/item-delete.html', {'item': item})
