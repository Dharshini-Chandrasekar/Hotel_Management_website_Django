import random
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from .forms import UserAccountForm, LoginForm
from .models import UserAccount, CartItem
from django.utils import timezone
from django.contrib import messages
from django.shortcuts import render, redirect

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent!")
            return redirect('contact')  # or wherever your contact url is named
    else:
        form = ContactForm()

    return render(request, 'webpage/contact.html', {'form': form})


# Register view
def register(request):
    redirect_to_cart = request.GET.get('next') == 'account'
    if request.method == 'POST':
        form = UserAccountForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  
            user.save()
            request.session['user_id'] = user.id
            request.session['user_name'] = user.name
            messages.success(request, "Account created successfully!")
            return redirect('account')
    else:
        form = UserAccountForm()
    return render(request, 'webpage/register.html', {'form': form})


from django.contrib.auth.hashers import check_password

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            try:
                user = UserAccount.objects.get(email=email)
                if check_password(password, user.password):
                    request.session['user_id'] = user.id
                    request.session['user_name'] = user.name
                    messages.success(request, f"Welcome back, {user.name}!")
                    return redirect('account')
                else:
                    messages.error(request, "Incorrect password.")
            except UserAccount.DoesNotExist:
                messages.error(request, "User does not exist.")
    else:
        form = LoginForm()

    return render(request, 'webpage/login.html', {'form': form})


# Logout view
def logout_view(request):
    request.session.flush()
    messages.success(request, "Logged out successfully.")
    return redirect('login')

# views.py

def account_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    
    user = UserAccount.objects.get(id=user_id)
    cart_items = CartItem.objects.filter(user_id=user_id)
    total = sum(item.price for item in cart_items)

    return render(request, 'webpage/account.html', {
        'user': user,
        'cart_items': cart_items,
        'total': total
    })


@csrf_exempt
def add_to_cart(request):
    user_id = request.session.get('user_id')
    if not user_id:
        messages.error(request, "You must register or login to order food.")
        return redirect('/register/?next=account')

    if request.method == 'POST':
        item_name = request.POST.get('name')  
        price = float(request.POST.get('price'))
        image = request.POST.get('image')

        if not CartItem.objects.filter(user_id=user_id, item_name=item_name).exists():
            CartItem.objects.create(user_id=user_id, item_name=item_name, price=price, image=image)
            messages.success(request, f"{item_name} added to cart.")
        else:
            messages.info(request, f"{item_name} already in cart.")
        return redirect('account')

    return redirect('menu')


# Cart view
def cart_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    cart_items = CartItem.objects.filter(user_id=user_id)
    total = sum(item.price for item in cart_items)
    return render(request, 'webpage/account.html', {'cart_items': cart_items, 'total': total})


# Remove item from cart
def remove_from_cart(request, item_id):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    CartItem.objects.filter(id=item_id, user_id=user_id).delete()
    messages.success(request, "Item removed from cart.")
    return redirect('account')


# Confirm order
def confirm_order(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    CartItem.objects.filter(user_id=user_id).delete()
    messages.success(request, "Order confirmed! Thank you.")
    return render(request, 'webpage/confirm.html')


def cuisine_redirect(request):
    cuisine = request.GET.get('cuisine')
    if cuisine == 'indian':
        return redirect('indian')
    elif cuisine == 'mexican':
        return redirect('mexican')
    elif cuisine == 'spanish':
        return redirect('spanish')
    elif cuisine == 'italian':
        return redirect('italian')
    elif cuisine == 'chinese':
        return redirect('chinese')
    elif cuisine == 'japanese':
        return redirect('japanese')
    elif cuisine == 'all':
        return redirect('all_cuisine')
    else:
        return redirect('home')

def menu(request):
    return render(request, 'webpage/menu.html')
def search(request):
    return render(request, 'webpage/search.html')
def home(request):
    return render(request, 'webpage/home.html')
def book_table(request):
    return render(request, 'webpage/book_table.html')
def about(request):
    return render(request, 'webpage/about.html')
def contact(request):
    return render(request, 'webpage/contact.html')
def menu(request):
    return render(request , 'webpage/menu.html')
def indian(request):
    return render(request, 'webpage/indian.html')
def chinese(request):
    return render(request, 'webpage/chinese.html')
def italian(request):
    return render(request , 'webpage/italian.html')
def japanese(request):
    return render(request, 'webpage/japanese.html')
def spanish(request):
    return render(request, 'webpage/spanish.html')
def mexican(request):
    return render(request, 'webpage/mexican.html')
def signup(request):
    return render(request, 'webpage/signup.html')
def order_history(request):
    return render(request, 'webpage/order_history.html')
def all_cuisine(request):
    cuisines = {
        'Indian': {
            'Starters': [
                {'name': 'Paneer Tikka', 'image': 'webpage/paneer_tikka.jpeg', 'desc': 'Grilled paneer cubes marinated in spices', 'price': '₹150'},
                {'name': 'Samosa', 'image': 'webpage/samosa.jpeg', 'desc': 'Crispy pastry filled with spicy potato', 'price': '₹30'},
                {'name': 'Chicken 65', 'image': 'webpage/chicken_65.webp', 'desc': 'Spicy deep-fried chicken', 'price': '₹40'},
                {'name': 'Aloo Tikki', 'image': 'webpage/aloo_tikki.webp', 'desc': 'Mashed potato patties with chutney', 'price': '₹40'},
                {'name': 'Hara Bhara Kebab', 'image': 'webpage/Hara_Bara_Kebab.webp', 'desc': 'Spinach and pea cutlets', 'price': '₹40'},
                {'name': 'Fish Amritsari', 'image': 'webpage/Fish_Amritsari.webp', 'desc': 'Spiced fried fish chunks', 'price': '₹40'},
                {'name': 'Mutton Seekh Kebab', 'image': 'webpage/Mutton_Seekh_Kebab.webp', 'desc': 'Spiced minced lamb skewers', 'price': '₹40'},
                {'name': 'Dahi Puri', 'image': 'webpage/dahi_puri.webp', 'desc': 'Crispy puris with yogurt and chutneys', 'price': '₹40'},
                {'name': 'Tandoori Chicken', 'image': 'webpage/chicken_tandoor.webp', 'desc': 'Clay oven-roasted spiced chicken', 'price': '₹40'},
                {'name': 'Masala Papad', 'image': 'webpage/masala_papad.webp', 'desc': 'Spiced salad on crispy papad', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Butter Chicken', 'image': 'webpage/butter_chicken.webp', 'desc': 'Creamy tomato-based chicken curry', 'price': '₹250'},
                {'name': 'Paneer Butter Masala', 'image': 'webpage/paneer_butter_masala.webp', 'desc': 'Cottage cheese in buttery gravy', 'price': '₹250'},
                {'name': 'Rogan Josh', 'image': 'webpage/rogan_josh.webp', 'desc': 'Spicy Kashmiri lamb curry', 'price': '₹250'},
                {'name': 'Dal Makhani', 'image': 'webpage/dal_makhani.webp', 'desc': 'Slow-cooked black lentils in cream', 'price': '₹250'},
                {'name': 'Chole Bhature', 'image': 'webpage/chole_bature.webp', 'desc': 'Spicy chickpeas with fried bread', 'price': '₹250'},
                {'name': 'Veg Biryani', 'image': 'webpage/veg_biryani.webp', 'desc': 'Fragrant basmati rice with spiced vegetables', 'price': '₹250'},
                {'name': 'Chicken Biryani', 'image': 'webpage/chicken_biryani.webp', 'desc': 'Aromatic rice layered with spiced chicken', 'price': '₹250'},
                {'name': 'Mutton Biryani', 'image': 'webpage/mutton_biryani.webp', 'desc': 'Slow-cooked mutton in saffron rice', 'price': '₹250'},
                {'name': 'Mushroom Biryani', 'image': 'webpage/mushroom_biryani.webp', 'desc': 'Spiced rice with sautéed mushrooms', 'price': '₹250'},
                {'name': 'Palak Paneer', 'image': 'webpage/palak_paneer.webp', 'desc': 'Spinach curry with paneer cubes', 'price': '₹250'},
                {'name': 'Malai Kofta', 'image': 'webpage/malai_kofta.webp', 'desc': 'Creamy curry with fried veggie balls', 'price': '₹250'},
                {'name': 'Chicken Chettinad', 'image': 'webpage/chicken_chettinad.webp', 'desc': 'South Indian-style spicy chicken', 'price': '₹250'},
                {'name': 'Fish Curry (Bengali Style)', 'image': 'webpage/fish_curry.webp', 'desc': 'Tangy mustard fish curry', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Garlic Naan', 'image': 'webpage/garlic_naan.webp', 'desc': 'Soft tandoori bread with garlic topping', 'price': '₹50'},
                {'name': 'Butter Naan', 'image': 'webpage/butter_naan.webp', 'desc': 'Fluffy naan brushed with butter', 'price': '₹50'},
                {'name': 'Plain Naan', 'image': 'webpage/plain_naan.webp', 'desc': 'Classic soft leavened flatbread', 'price': '₹50'},
                {'name': 'Roti', 'image': 'webpage/roti.webp', 'desc': 'Whole wheat flatbread', 'price': '₹50'},
                {'name': 'Paratha', 'image': 'webpage/paratha_naan.webp', 'desc': 'Flaky layered Indian bread', 'price': '₹50'},
                {'name': 'Jeera Rice', 'image': 'webpage/jeera_rice.webp', 'desc': 'Basmati rice with cumin seeds', 'price': '₹50'},
                {'name': 'Veg Pulao', 'image': 'webpage/veg_pulao.webp', 'desc': 'Mild rice dish with mixed veggies', 'price': '₹50'},
                {'name': 'Paneer Pulao', 'image': 'webpage/paneer_pulao.webp', 'desc': 'Fragrant rice with paneer cubes', 'price': '₹50'},
                {'name': 'Curd Rice', 'image': 'webpage/curd_rice.webp', 'desc': 'Creamy yogurt rice with tempering', 'price': '₹50'},
                {'name': 'Raita', 'image': 'webpage/raita.webp', 'desc': 'Yogurt with boondi and pineapple', 'price': '₹50'},
                {'name': 'Masala Khichdi', 'image': 'webpage/masala_khichdi.webp', 'desc': 'Spiced rice-lentil comfort food', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Masala Chai', 'image': 'webpage/masala_chai.webp', 'desc': 'Spiced Indian tea with milk', 'price': '₹20'},
                {'name': 'Sweet Lassi', 'image': 'webpage/sweet lassi.webp', 'desc': 'Chilled sweet yogurt drink', 'price': '₹20'},
                {'name': 'Salted Lassi', 'image': 'webpage/salted_lassi.webp', 'desc': 'Savory yogurt drink with cumin', 'price': '₹20'},
                {'name': 'Nimbu Pani', 'image': 'webpage/nimbu_pani.webp', 'desc': 'Refreshing lemon water with spices', 'price': '₹20'},
                {'name': 'Jal Jeera', 'image': 'webpage/jal_jeera.webp', 'desc': 'Tangy cumin-flavored drink', 'price': '₹20'},
                {'name': 'Aam Panna', 'image': 'webpage/aam_panna.webp', 'desc': 'Raw mango cooler with mint', 'price': '₹20'},
                {'name': 'Mojito', 'image': 'webpage/mojito.webp', 'desc': 'Minty lime soda refreshment', 'price': '₹20'},
                {'name': 'Pineapple Juice', 'image': 'webpage/pineapple_juice.webp', 'desc': 'Freshly pressed tropical juice', 'price': '₹20'},
                {'name': 'Fruit Mixer', 'image': 'webpage/fruit_mixer_juice.webp', 'desc': 'Chilled blend of seasonal fruits', 'price': '₹20'},
                {'name': 'Buttermilk', 'image': 'webpage/buttermilk.webp', 'desc': 'Spiced yogurt-based drink', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Gulab Jamun', 'image': 'webpage/gulab_jamun.webp', 'desc': 'Fried milk balls in syrup', 'price': '₹60'},
                {'name': 'Rasgulla', 'image': 'webpage/rasagulla.webp', 'desc': 'Soft cheese balls soaked in syrup', 'price': '₹60'},
                {'name': 'Jalebi', 'image': 'webpage/jalebi.webp', 'desc': 'Crispy sugar-dipped spirals', 'price': '₹60'},
                {'name': 'Kheer', 'image': 'webpage/kheer.webp', 'desc': 'Creamy rice pudding with nuts', 'price': '₹60'},
                {'name': 'Gajar Ka Halwa', 'image': 'webpage/gajar_ka_halwa.webp', 'desc': 'Carrot dessert cooked in ghee', 'price': '₹60'},
                {'name': 'Kulfi', 'image': 'webpage/kulfi.webp', 'desc': 'Traditional Indian frozen dessert', 'price': '₹60'},
                {'name': 'Rasmalai', 'image': 'webpage/rasamalai.webp', 'desc': 'Paneer discs in saffron milk', 'price': '₹60'},
                {'name': 'Mysore Pak', 'image': 'webpage/mysorepak.webp', 'desc': 'Gram flour sweet rich in ghee', 'price': '₹60'},
                {'name': 'Soan Papdi', 'image': 'webpage/soan_papdi.webp', 'desc': 'Flaky sweet with cardamom flavor', 'price': '₹60'},
                {'name': 'Payasam', 'image': 'webpage/payasam.webp', 'desc': 'South Indian milk pudding', 'price': '₹60'},
            ],   
            'Snacks': [
                {'name': 'Pav Bhaji', 'image': 'webpage/pav_baji.webp', 'desc': 'Spiced mashed veggies with buns', 'price': '₹70'},
                {'name': 'Vada Pav', 'image': 'webpage/vada_pav.webp', 'desc': 'Fried potato patty in a bun', 'price': '₹70'},
                {'name': 'Pani Puri', 'image': 'webpage/pani_puri.webp', 'desc': 'Crisp puris with tangy water', 'price': '₹70'},
                {'name': 'Bhel Puri', 'image': 'webpage/bhel_puri.webp', 'desc': 'Puffed rice with veggies & chutney', 'price': '₹70'},
                {'name': 'Egg Roll', 'image': 'webpage/egg_roll.webp', 'desc': 'Spiced egg wrap in paratha', 'price': '₹70'},
            ],
        },
        'italian': {
            'Starters': [
                {'name': 'Bruschetta', 'image': 'webpage/Bruschetta.jpeg', 'desc': 'Grilled bread topped with tomato, basil & olive oil', 'price': '₹150'},
                {'name': 'Caprese Salad', 'image': 'webpage/Caprese Salad.webp', 'desc': 'Fresh mozzarella, tomatoes & basil drizzled with balsamic', 'price': '₹30'},
                {'name': 'Arancini', 'image': 'webpage/Arancini.webp', 'desc': 'Crispy rice balls stuffed with cheese or meat', 'price': '₹40'},
                {'name': 'Garlic Bread', 'image': 'webpage/Garlic Bread.webp', 'desc': 'Toasted bread with garlic butter and herbs', 'price': '₹40'},
                {'name': 'Antipasto Platter', 'image': 'webpage/Antipasto Platter.webp', 'desc': 'Cured meats, cheeses, olives & marinated veggies', 'price': '₹40'},
                {'name': 'Focaccia', 'image': 'webpage/Focaccia.webp', 'desc': 'Soft olive oil flatbread with herbs', 'price': '₹40'},
                {'name': 'Mozzarella Sticks', 'image': 'webpage/Mozzarella Sticks.webp', 'desc': 'Breaded, fried cheese sticks with marinara dip', 'price': '₹40'},
                {'name': 'Stuffed Mushrooms', 'image': 'webpage/Stuffed Mushrooms.webp', 'desc': 'Mushrooms filled with herbed cheese or breadcrumbs', 'price': '₹40'},
                {'name': 'Zucchini Fritti', 'image': 'webpage/Zucchini Fritti.webp', 'desc': 'Lightly fried zucchini slices with seasoning', 'price': '₹40'},
                {'name': 'Calamari Fritti', 'image': 'webpage/Calamari Fritti.webp', 'desc': 'Crispy fried squid rings served with lemon & dip', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Margherita Pizza', 'image': 'webpage/Margherita Pizza.webp', 'desc': 'Classic pizza with tomato, mozzarella & basil', 'price': '₹250'},
                {'name': 'Pepperoni Pizza', 'image': 'webpage/Pepperoni Pizza.webp', 'desc': 'Mozzarella pizza topped with spicy pepperoni', 'price': '₹250'},
                {'name': 'Spaghetti Carbonara', 'image': 'webpage/Spaghetti Carbonara.webp', 'desc': 'Pasta in creamy egg, cheese & pancetta sauce', 'price': '₹250'},
                {'name': 'Fettuccine Alfredo', 'image': 'webpage/Fettuccine Alfredo.webp', 'desc': 'Rich, creamy white sauce with fettuccine pasta', 'price': '₹250'},
                {'name': 'Lasagna', 'image': 'webpage/Lasagna.webp', 'desc': 'Layered pasta with meat, cheese & tomato sauce', 'price': '₹250'},
                {'name': 'Ravioli', 'image': 'webpage/Ravioli.webp', 'desc': 'Pasta pockets stuffed with spinach & ricotta', 'price': '₹250'},
                {'name': 'Penne Arrabiata', 'image': 'webpage/Penne Arrabiata.webp', 'desc': 'Penne in spicy garlic-tomato chili sauce', 'price': '₹250'},
                {'name': 'Gnocchi in Pesto', 'image': 'webpage/Gnocchi in Pesto.webp', 'desc': 'Soft potato dumplings tossed in basil pesto', 'price': '₹250'},
                {'name': 'Chicken Parmigiana', 'image': 'webpage/Chicken Parmigiana.webp', 'desc': 'Breaded chicken with marinara & melted cheese', 'price': '₹250'},
                {'name': 'Mushroom Risotto', 'image': 'webpage/Mushroom Risotto.webp', 'desc': 'Creamy arborio rice with sautéed mushrooms', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Caesar Salad', 'image': 'webpage/Caesar Salad.webp', 'desc': 'Romaine, parmesan & Caesar dressing', 'price': '₹50'},
                {'name': 'Grilled Vegetables', 'image': 'webpage/Grilled Vegetables.webp', 'desc': 'Seasonal veggies with herbs', 'price': '₹50'},
                {'name': 'Italian Roasted Potatoes', 'image': 'webpage/Italian Roasted Potatoes.webp', 'desc': 'Crispy, herbed potatoes', 'price': '₹50'},
                {'name': 'Olive Tapenade', 'image': 'webpage/Olive Tapenade.webp', 'desc': 'Olive-garlic spread', 'price': '₹50'},
                {'name': 'Cheese Platter', 'image': 'webpage/cheese platter.jpeg', 'desc': 'Selection of Italian cheeses', 'price': '₹50'},
                {'name': 'Garlic Breadsticks', 'image': 'webpage/Garlic Breadsticks.jpeg', 'desc': 'Buttery, garlic-flavored sticks', 'price': '₹50'},
                {'name': 'Pasta Salad', 'image': 'webpage/Pasta Salad.webp', 'desc': 'Cold pasta tossed with veggies & herbs', 'price': '₹50'},
                {'name': 'Polenta Fries', 'image': 'webpage/Polenta Fries.webp', 'desc': 'Fried cornmeal sticks', 'price': '₹50'},
                {'name': 'Caponata', 'image': 'webpage/Caponata.webp', 'desc': 'Sweet-sour eggplant relish', 'price': '₹50'},
                {'name': 'Marinara Dip', 'image': 'webpage/Marinara Dip.webp', 'desc': 'Tomato dip for breads & snacks', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Italian Soda', 'image': 'webpage/Italian Soda.webp', 'desc': 'Flavored sparkling drink', 'price': '₹20'},
                {'name': 'Espresso', 'image': 'webpage/Espresso.webp', 'desc': 'Strong Italian black coffee', 'price': '₹20'},
                {'name': 'Cappuccino', 'image': 'webpage/Cappuccino.webp', 'desc': 'Frothy coffee with milk', 'price': '₹20'},
                {'name': 'Lemoncello', 'image': 'webpage/Lemoncello.webp', 'desc': 'Lemon-flavored drink (mocktail)', 'price': '₹20'},
                {'name': 'Sparkling Water', 'image': 'webpage/Sparkling Water.webp', 'desc': 'Chilled fizzy mineral water', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Tiramisu', 'image': 'webpage/Tiramisu.webp', 'desc': 'Coffee-soaked ladyfingers & mascarpone', 'price': '₹60'},
                {'name': 'Panna Cotta', 'image': 'webpage/Panna Cotta.webp', 'desc': 'Creamy set vanilla pudding', 'price': '₹60'},
                {'name': 'Cannoli', 'image': 'webpage/Cannoli.webp', 'desc': 'Crispy pastry filled with sweet ricotta', 'price': '₹60'},
                {'name': 'Gelato', 'image': 'webpage/Gelato.webp', 'desc': 'Italian-style creamy ice cream', 'price': '₹60'},
                {'name': 'Biscotti', 'image': 'webpage/Biscotti.webp', 'desc': 'Twice-baked almond cookies', 'price': '₹60'},
                {'name': 'Affogato', 'image': 'webpage/Affogato.webp', 'desc': 'Ice cream drowned in espresso', 'price': '₹60'},
                {'name': 'Ricotta Cheesecake', 'image': 'webpage/Ricotta Cheesecake.webp', 'desc': 'Light, creamy cheesecake', 'price': '₹60'},
                {'name': 'Zabaglione', 'image': 'webpage/Zabaglione.webp', 'desc': 'Whipped egg yolk & wine dessert', 'price': '₹60'},
                {'name': 'Chocolate Salami', 'image': 'webpage/Chocolate Salami.webp', 'desc': 'No-bake chocolate & nut log', 'price': '₹60'},
                {'name': 'Sfogliatelle', 'image': 'webpage/Sfogliatelle.webp', 'desc': 'Layered pastry with sweet filling', 'price': '₹60'},
            ]
        },

        'Japanese': {
            'Starters': [
                {'name': 'Edamame', 'image': 'webpage/Edamame.webp', 'desc': 'Pan-fried dumplings with juicy filling', 'price': '₹150'},
                {'name': 'Gyoza', 'image': 'webpage/Gyoza.webp', 'desc': 'Deep-fried marinated chicken wings', 'price': '₹30'},
                {'name': 'Agedashi Tofu', 'image': 'webpage/Agedashi Tofu.webp', 'desc': 'Crispy tofu in light soy broth', 'price': '₹40'},
                {'name': 'Chicken Karaage', 'image': 'webpage/Chicken Karaage.jpeg', 'desc': 'Japanese-style fried chicken bites', 'price': '₹40'},
                {'name': 'Ebi Fry', 'image': 'webpage/Ebi Fry.webp', 'desc': 'Breaded deep-fried prawns', 'price': '₹40'},
                {'name': 'Takoyaki', 'image': 'webpage/Takoyaki.webp', 'desc': 'Octopus-filled balls with mayo and bonito flakes', 'price': '₹40'},
                {'name': 'Miso Soup', 'image': 'webpage/Miso Soup.jpeg', 'desc': 'Soybean broth with tofu and seaweed', 'price': '₹40'},
                {'name': 'Tempura', 'image': 'webpage/Tempura.webp', 'desc': 'Battered and fried shrimp or vegetables', 'price': '₹40'},
                {'name': 'Seaweed Salad', 'image': 'webpage/Seaweed Salad.jpeg', 'desc': 'Sesame-seasoned wakame seaweed', 'price': '₹40'},
                {'name': 'Yakitori', 'image': 'webpage/Yakitori.jpg', 'desc': 'Grilled chicken skewers with tare sauce', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Sushi Platter', 'image': 'webpage/Sushi Platter.webp', 'desc': 'Nigiri, maki & uramaki with fresh fillings', 'price': '₹250'},
                {'name': 'Ramen', 'image': 'webpage/Ramen.jpeg', 'desc': 'Noodles in rich broth with toppings', 'price': '₹250'},
                {'name': 'Udon Noodles', 'image': 'webpage/Udon Noodles.webp', 'desc': 'Thick wheat noodles in savory broth', 'price': '₹250'},
                {'name': 'Tonkatsu', 'image': 'webpage/Tonkatsu.webp', 'desc': 'Crispy pork cutlet with sauce', 'price': '₹250'},
                {'name': 'Chicken Katsu Curry', 'image': 'webpage/Chicken Katsu Curry.webp', 'desc': 'Breaded chicken with curry', 'price': '₹250'},
                {'name': 'Soba Noodles', 'image': 'webpage/Soba Noodles.webp', 'desc': 'Buckwheat noodles hot or cold', 'price': '₹250'},
                {'name': 'Teriyaki Chicken', 'image': 'webpage/Teriyaki Chicken.webp', 'desc': 'Grilled chicken in teriyaki sauce', 'price': '₹250'},
                {'name': 'Salmon Donburi', 'image': 'webpage/Salmon Donburi.jpeg', 'desc': 'Rice bowl with grilled salmon', 'price': '₹250'},
                {'name': 'Okonomiyaki', 'image': 'webpage/Okonomiyaki.webp', 'desc': 'Savory pancake with toppings', 'price': '₹250'},
                {'name': 'Chirashi Bowl', 'image': 'webpage/Chirashi Bowl.webp', 'desc': 'Sushi rice with assorted sashimi', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Steamed Rice', 'image': 'webpage/Steamed Rice.webp', 'desc': 'Plain white rice', 'price': '₹50'},
                {'name': 'Tamagoyaki', 'image': 'webpage/Tamagoyaki.webp', 'desc': 'Sweet rolled omelet', 'price': '₹50'},
                {'name': 'Pickled Vegetables', 'image': 'webpage/Pickled Vegetables.webp', 'desc': 'Seasonal pickles', 'price': '₹50'},
                {'name': 'Japanese Potato Salad', 'image': 'webpage/Japanese Potato Salad.jpeg', 'desc': 'Creamy salad with vegetables', 'price': '₹50'},
                {'name': 'Daikon Radish Salad', 'image': 'webpage/Daikon Radish Salad.webp', 'desc': 'Fresh salad with grated radish', 'price': '₹50'},
                {'name': 'Onigiri', 'image': 'webpage/Onigiri.jpeg', 'desc': 'Rice balls with savory fillings', 'price': '₹50'},
                {'name': 'Kimchi (fusion)', 'image': 'webpage/Kimchi.webp', 'desc': 'Spicy fermented cabbage', 'price': '₹50'},
                {'name': 'Shishito Peppers', 'image': 'webpage/Shishito Peppers.webp', 'desc': 'Mild blistered green peppers', 'price': '₹50'},
                {'name': 'Tsukemono', 'image': 'webpage/Tsukemono.webp', 'desc': 'Traditional pickled vegetables', 'price': '₹50'},
                {'name': 'Lotus Root Chips', 'image': 'webpage/Lotus Root Chips.webp', 'desc': 'Crispy fried lotus slices', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Matcha Tea', 'image': 'webpage/Matcha Tea.webp', 'desc': 'Traditional green tea', 'price': '₹20'},
                {'name': 'Ramune Soda', 'image': 'webpage/Ramune Soda.webp', 'desc': 'Fizzy soda with marble cap', 'price': '₹20'},
                {'name': 'Yuzu Lemonade', 'image': 'webpage/Yuzu Lemonade.jpeg', 'desc': 'Citrusy yuzu drink', 'price': '₹20'},
                {'name': 'Green Tea Smoothie', 'image': 'webpage/Green Tea.webp', 'desc': 'Blended tea with milk', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Mochi', 'image': 'webpage/Mochi.webp', 'desc': 'Sweet rice cake', 'price': '₹60'},
                {'name': 'Dorayaki', 'image': 'webpage/Dorayaki.webp', 'desc': 'Red bean pancake sandwich', 'price': '₹60'},
                {'name': 'Matcha Ice Cream', 'image': 'webpage/Matcha Ice Cream.webp', 'desc': 'Green tea flavored ice cream', 'price': '₹60'},
                {'name': 'Anmitsu', 'image': 'webpage/Anmitsu.jpeg', 'desc': 'Jelly with fruits & syrup', 'price': '₹60'},
                {'name': 'Daifuku', 'image': 'webpage/Daifuku.webp', 'desc': 'Mochi with red bean paste', 'price': '₹60'},
                {'name': 'Taiyaki', 'image': 'webpage/Taiyaki.webp', 'desc': 'Fish-shaped pastry with filling', 'price': '₹60'},
                {'name': 'Hokkaido Cheesecake', 'image': 'webpage/Hokkaido Cheesecake.jpeg', 'desc': 'Fluffy cheesecake', 'price': '₹60'},
                {'name': 'Yuzu Sorbet', 'image': 'webpage/Yuzu Sorbet.webp', 'desc': 'Frozen yuzu dessert', 'price': '₹60'},
                {'name': 'Sweet Red Bean Soup', 'image': 'webpage/Sweet Red Bean Soup.webp', 'desc': 'Warm red bean dessert soup', 'price': '₹60'},
                {'name': 'Black Sesame Ice Cream', 'image': 'webpage/Black Sesame Ice Cream.webp', 'desc': 'Nutty sesame ice cream', 'price': '₹60'},
            ],
            'Snacks': [
                {'name': 'Sushi Sandwich', 'image': 'webpage/Sushi Sandwich.webp', 'desc': 'Sushi layered like sandwich', 'price': '₹70'},
                {'name': 'Katsu Sando', 'image': 'webpage/Katsu Sando.webp', 'desc': 'Fried cutlet sandwich', 'price': '₹70'},
                {'name': 'Rice Crackers', 'image': 'webpage/Rice Crackers.webp', 'desc': 'Crunchy rice snacks', 'price': '₹70'},
                {'name': 'Japanese Pancake Bites', 'image': 'webpage/Japanese Pancake Bites.webp', 'desc': 'Mini fluffy pancakes', 'price': '₹70'},
                {'name': 'Pocky Sticks', 'image': 'webpage/Pocky Sticks.webp', 'desc': 'Chocolate-covered biscuit sticks', 'price': '₹70'},
            ]
        },
    'chinese' : {
            'Starters': [
                {'name': 'Spring Rolls', 'image': 'webpage/Spring Rolls.webp', 'desc': 'Crispy rolls with spiced veggie filling', 'price': '₹150'},
                {'name': 'Chicken Lollipop', 'image': 'webpage/Chicken Lollipop.webp', 'desc': 'Deep-fried marinated chicken wings', 'price': '₹30'},
                {'name': 'Veg Manchurian', 'image': 'webpage/Veg Manchurian.webp', 'desc': 'Fried veggie balls in tangy sauce', 'price': '₹40'},
                {'name': 'Chicken Satay', 'image': 'webpage/Chicken Satay.webp', 'desc': 'Grilled chicken skewers with peanut dip', 'price': '₹40'},
                {'name': 'Prawn Tempura', 'image': 'webpage/Prawn Tempura.webp', 'desc': 'Lightly battered crispy fried prawns', 'price': '₹40'},
                {'name': 'Crispy Chilli Baby Corn', 'image': 'webpage/Crispy Chilli Baby Corn.webp', 'desc': 'Fried baby corn tossed in spicy sauce', 'price': '₹40'},
                {'name': 'Chicken Wings', 'image': 'webpage/Chicken Wings.webp', 'desc': 'Juicy wings glazed in Asian sauces', 'price': '₹40'},
                {'name': 'Fried Wontons', 'image': 'webpage/Fried Wontons.webp', 'desc': 'Crispy dumplings filled with meat or veg', 'price': '₹40'},
                {'name': 'Schezwan Paneer', 'image': 'webpage/Schezwan Paneer.webp', 'desc': 'Paneer cubes in fiery Schezwan sauce', 'price': '₹40'},
                {'name': 'Dragon Chicken', 'image': 'webpage/Dragon Chicken.webp', 'desc': 'Spicy Indo-Chinese style chicken bites', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Kung Pao Chicken', 'image': 'webpage/Kung Pao Chicken.webp', 'desc': 'Stir-fried chicken with peanuts & chilies', 'price': '₹250'},
                {'name': 'Sweet and Sour Pork', 'image': 'webpage/Sweet and Sour Pork.webp', 'desc': 'Pork in tangy pineapple sauce', 'price': '₹250'},
                {'name': 'Hunan Chicken', 'image': 'webpage/Hunan Chicken.webp', 'desc': 'Chicken in hot garlic-soy sauce', 'price': '₹250'},
                {'name': 'Schezwan Fried Rice', 'image': 'webpage/Schezwan Fried Rice.webp', 'desc': 'Spicy rice with mixed veggies/meat', 'price': '₹250'},
                {'name': 'Veg Hakka Noodles', 'image': 'webpage/Veg Hakka Noodles.webp', 'desc': 'Stir-fried noodles with vegetables', 'price': '₹250'},
                {'name': 'Chicken Chow Mein', 'image': 'webpage/Chicken Chow Mein.webp', 'desc': 'Noodles tossed with chicken and sauces', 'price': '₹250'},
                {'name': 'Tofu in Black Bean Sauce', 'image': 'webpage/Tofu in Black Bean Sauce.webp', 'desc': 'Tofu in savory bean sauce', 'price': '₹250'},
                {'name': 'Egg Fried Rice', 'image': 'webpage/Egg Fried Rice.webp', 'desc': 'Fragrant rice tossed with scrambled eggs', 'price': '₹250'},
                {'name': 'Sizzling Lamb', 'image': 'webpage/Sizzling Lamb.webp', 'desc': 'Tender lamb served on hot sizzler plate', 'price': '₹250'},
                {'name': 'Mapo Tofu', 'image': 'webpage/Mapo Tofu.webp', 'desc': 'Spicy tofu in chili bean sauce', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Steamed Rice', 'image': 'webpage/Steamed Rice.webp', 'desc': 'Fluffy plain jasmine rice', 'price': '₹50'},
                {'name': 'Jasmine Rice', 'image': 'webpage/Jasmine Rice.webp', 'desc': 'Aromatic long-grain rice', 'price': '₹50'},
                {'name': 'Garlic Noodles', 'image': 'webpage/Garlic Noodles.webp', 'desc': 'Buttered noodles with garlic flavor', 'price': '₹50'},
                {'name': 'Scallion Pancakes', 'image': 'webpage/Scallion Pancakes.webp', 'desc': 'Crispy flatbread with green onions', 'price': '₹50'},
                {'name': 'Stir Fried Veggies', 'image': 'webpage/Stir Fried Veggies.webp', 'desc': 'Mixed veggies in light soy glaze', 'price': '₹50'},
                {'name': 'Dumplings (Veg/Chicken)', 'image': 'webpage/Dumplings.webp', 'desc': 'Steamed or fried filled parcels', 'price': '₹50'},
                {'name': 'Bao Buns', 'image': 'webpage/Bao Buns.webp', 'desc': 'Soft steamed buns with savory filling', 'price': '₹50'},
                {'name': 'Tofu Rolls', 'image': 'webpage/Tofu Rolls.webp', 'desc': 'Tofu stuffed in rice sheets', 'price': '₹50'},
                {'name': 'Crispy Lotus Stem', 'image': 'webpage/Crispy Lotus Stem.webp', 'desc': 'Thin lotus root slices fried and spiced', 'price': '₹50'},
                {'name': 'Egg Foo Young', 'image': 'webpage/Egg Foo Young.webp', 'desc': 'Chinese-style omelette with veggies/meat', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Jasmine Tea', 'image': 'webpage/Jasmine Tea.webp', 'desc': 'Floral-scented Chinese tea', 'price': '₹20'},
                {'name': 'Chinese Herbal Tea', 'image': 'webpage/Chinese Herbal Tea.webp', 'desc': 'Mild, health-boosting herbal blend', 'price': '₹20'},
                {'name': 'Iced Green Tea', 'image': 'webpage/Iced Green Tea.webp', 'desc': 'Chilled tea with earthy flavor', 'price': '₹20'},
                {'name': 'Lychee Juice', 'image': 'webpage/Lychee Juice.webp', 'desc': 'Sweet tropical lychee drink', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Sesame Balls', 'image': 'webpage/Sesame Balls.webp', 'desc': 'Fried rice balls with sweet filling', 'price': '₹60'},
                {'name': 'Mango Pudding', 'image': 'webpage/Mango Pudding.webp', 'desc': 'Creamy mango-flavored dessert', 'price': '₹60'},
                {'name': 'Fried Ice Cream', 'image': 'webpage/Fried Ice Cream.webp', 'desc': 'Ice cream inside a hot crispy shell', 'price': '₹60'},
                {'name': 'Red Bean Cake', 'image': 'webpage/Red Bean Cake.webp', 'desc': 'Sweet cake with red bean paste', 'price': '₹60'},
                {'name': 'Chinese Almond Cookies', 'image': 'webpage/Chinese Almond Cookies.webp', 'desc': 'Crunchy almond-flavored cookies', 'price': '₹60'},
                {'name': 'Coconut Milk Jelly', 'image': 'webpage/Coconut Milk Jelly.webp', 'desc': 'Soft jelly with coconut milk flavor', 'price': '₹60'},
                {'name': 'Fortune Cookies', 'image': 'webpage/Fortune Cookies.webp', 'desc': 'Sweet crisp cookies with paper messages', 'price': '₹60'},
                {'name': 'Banana Fritters', 'image': 'webpage/Banana Fritters.webp', 'desc': 'Deep-fried banana in sweet batter', 'price': '₹60'},
                {'name': 'Sweet Tofu Pudding', 'image': 'webpage/Sweet Tofu Pudding.webp', 'desc': 'Silky tofu with sweet syrup', 'price': '₹60'},
                {'name': 'Honey Glazed Fruits', 'image': 'webpage/Honey Glazed Fruits.jpeg', 'desc': 'Fruit slices coated with warm honey', 'price': '₹60'},
            ],
            'Snacks / Street Style': [
                {'name': 'Chicken Spring Bao', 'image': 'webpage/Chicken Spring Bao.webp', 'desc': 'Mini buns filled with spicy chicken', 'price': '₹70'},
                {'name': 'Dim Sums (Assorted)', 'image': 'webpage/Dim Sums (Assorted).webp', 'desc': 'Bite-sized dumplings with fillings', 'price': '₹70'},
                {'name': 'Rice Paper Rolls', 'image': 'webpage/Rice Paper Rolls.webp', 'desc': 'Fresh veggie rolls in rice paper', 'price': '₹70'},
                {'name': 'Egg Rolls', 'image': 'webpage/Egg Rolls.webp', 'desc': 'Crispy wraps with egg and veggie mix', 'price': '₹70'},
                {'name': 'Prawn Crackers', 'image': 'webpage/Prawn Crackers.webp', 'desc': 'Crunchy shrimp-flavored snack', 'price': '₹70'},
            ]
        },
        'Spanish': {
            'Starters': [
                {'name': 'Patatas Bravas', 'image': 'webpage/Patatas Bravas.webp', 'desc': 'Fried potato cubes with spicy tomato sauce', 'price': '₹150'},
                {'name': 'Croquetas', 'image': 'webpage/Croquetas.webp', 'desc': 'Crispy bites with creamy ham or chicken filling', 'price': '₹30'},
                {'name': 'Pan con Tomate', 'image': 'webpage/Pan con Tomate.webp', 'desc': 'Toasted bread with fresh tomato & olive oil', 'price': '₹40'},
                {'name': 'Garlic Prawns (Gambas al Ajillo)', 'image': 'webpage/Garlic Prawns.webp', 'desc': 'Sizzling prawns in garlic oil', 'price': '₹40'},
                {'name': 'Spanish Omelette (Tortilla Española)', 'image': 'webpage/Spanish Omelette.webp', 'desc': 'Potato & onion egg omelet', 'price': '₹40'},
                {'name': 'Albondigas (Meatballs)', 'image': 'webpage/Albondigas.webp', 'desc': 'Juicy meatballs in rich tomato sauce', 'price': '₹40'},
                {'name': 'Boquerones (Anchovies)', 'image': 'webpage/Boquerones.webp', 'desc': 'Pickled white anchovies in olive oil', 'price': '₹40'},
                {'name': 'Empanadas', 'image': 'webpage/Empanada.webp', 'desc': 'Flaky pastry filled with meat or vegetables', 'price': '₹40'},
                {'name': 'Pimientos de Padrón', 'image': 'webpage/Pimientos de Padrón.webp', 'desc': 'Fried green peppers with sea salt', 'price': '₹40'},
                {'name': 'Chorizo in Wine', 'image': 'webpage/Chorizo in Wine.webp', 'desc': 'Spanish sausage simmered in red wine', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Paella', 'image': 'webpage/Paella.webp', 'desc': 'Saffron rice with seafood, chicken, or vegetables', 'price': '₹250'},
                {'name': 'Pollo al Ajillo', 'image': 'webpage/Pollo al Ajillo.webp', 'desc': 'Garlic-marinated chicken', 'price': '₹250'},
                {'name': 'Fabada Asturiana', 'image': 'webpage/Fabada Asturiana.webp', 'desc': 'Rich bean stew with chorizo', 'price': '₹250'},
                {'name': 'Fideuà', 'image': 'webpage/Fideuà.webp', 'desc': 'Noodle-based seafood paella', 'price': '₹250'},
                {'name': 'Gazpacho', 'image': 'webpage/Gazpacho.webp', 'desc': 'Cold tomato-based vegetable soup', 'price': '₹250'},
                {'name': 'Bacalao al Pil Pil', 'image': 'webpage/Bacalao al Pil Pil.webp', 'desc': 'Cod in garlic and olive oil sauce', 'price': '₹250'},
                {'name': 'Calamares', 'image': 'webpage/Calamares.jpeg', 'desc': 'Fried squid rings', 'price': '₹250'},
                {'name': 'Spanish Stew', 'image': 'webpage/Spanish Stew.webp', 'desc': 'Slow-cooked meat and veggie stew', 'price': '₹250'},
                {'name': 'Grilled Sardines', 'image': 'webpage/Grilled Sardines.webp', 'desc': 'Fresh sardines with herbs', 'price': '₹250'},
                {'name': 'Escalivada', 'image': 'webpage/Escalivada.webp', 'desc': 'Grilled veggies in olive oil', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Spanish Rice', 'image': 'webpage/Spanish Rice.webp', 'desc': 'Seasoned rice with mild spices', 'price': '₹50'},
                {'name': 'Manchego Cheese', 'image': 'webpage/Manchego Cheese.webp', 'desc': 'Aged sheep milk cheese', 'price': '₹50'},
                {'name': 'Marinated Olives', 'image': 'webpage/Marinated Olives.webp', 'desc': 'Olives in herbs and spices', 'price': '₹50'},
                {'name': 'Aioli', 'image': 'webpage/Aioli.webp', 'desc': 'Garlic-flavored creamy dip', 'price': '₹50'},
                {'name': 'Ensaladilla Rusa', 'image': 'webpage/Ensaladilla Rusa.webp', 'desc': 'Potato salad with mayo & veggies', 'price': '₹50'},
                {'name': 'Grilled Peppers', 'image': 'webpage/Grilled Peppers.webp', 'desc': 'Charred bell peppers', 'price': '₹50'},
                {'name': 'Baguette Slices', 'image': 'webpage/Baguette Slices.webp', 'desc': 'Crusty bread rounds', 'price': '₹50'},
                {'name': 'Roasted Chickpeas', 'image': 'webpage/Roasted Chickpeas.webp', 'desc': 'Crispy spiced chickpeas', 'price': '₹50'},
                {'name': 'Spanish Beans', 'image': 'webpage/Spanish Beans.webp', 'desc': 'Beans sautéed in tomato sauce', 'price': '₹50'},
                {'name': 'Escabeche', 'image': 'webpage/Escabeche.webp', 'desc': 'Pickled fish or vegetables', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Sangria', 'image': 'webpage/Sangria.webp', 'desc': 'Fruity wine punch (mocktail available)', 'price': '₹20'},
                {'name': 'Tinto de Verano', 'image': 'webpage/Tinto de Verano.webp', 'desc': 'Wine with lemon soda', 'price': '₹20'},
                {'name': 'Spanish Lemonade', 'image': 'webpage/Spanish Lemonade.webp', 'desc': 'Lemon & mint cooler', 'price': '₹20'},
                {'name': 'Café con Leche', 'image': 'webpage/Cafe con Leche.webp', 'desc': 'Spanish-style coffee with milk', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Crema Catalana', 'image': 'webpage/Crema Catalana.webp', 'desc': 'Spanish crème brûlée', 'price': '₹60'},
                {'name': 'Tarta de Santiago', 'image': 'webpage/Tarta de Santiago.jpeg', 'desc': 'Almond cake with sugar cross', 'price': '₹60'},
                {'name': 'Churros con Chocolate', 'image': 'webpage/Churros con Chocolate.webp', 'desc': 'Fried dough with hot chocolate', 'price': '₹60'},
                {'name': 'Flan Español', 'image': 'webpage/Flan Español.webp', 'desc': 'Classic caramel custard', 'price': '₹60'},
                {'name': 'Polvorones', 'image': 'webpage/Polvorones.webp', 'desc': 'Crumbly almond shortbread', 'price': '₹60'},
                {'name': 'Arroz con Leche', 'image': 'webpage/Arroz con Leche.webp', 'desc': 'Creamy rice pudding', 'price': '₹60'},
                {'name': 'Torrijas', 'image': 'webpage/Torrijas.webp', 'desc': 'Spanish-style French toast', 'price': '₹60'},
                {'name': 'Ensaimada', 'image': 'webpage/Ensaimada.webp', 'desc': 'Spiral-shaped sweet pastry', 'price': '₹60'},
                {'name': 'Almond Cake', 'image': 'webpage/Almond Cake.webp', 'desc': 'Moist nutty cake', 'price': '₹60'},
                {'name': 'Leche Frita', 'image': 'webpage/Leche Frita.webp', 'desc': 'Fried milk pudding', 'price': '₹60'},
            ],
            'Snacks / Street Style': [
                {'name': 'Mini Paella Balls', 'image': 'webpage/Mini Paella Balls.webp', 'desc': 'Fried rice balls with paella filling', 'price': '₹70'},
                {'name': 'Tapas Platter', 'image': 'webpage/Tapas Platter.webp', 'desc': 'Assorted small Spanish bites', 'price': '₹70'},
                {'name': 'Spanish Tomato Toast', 'image': 'webpage/Spanish Tomato Toast.webp', 'desc': 'Bread with tomato and garlic', 'price': '₹70'},
                {'name': 'Olive & Cheese Bites', 'image': 'webpage/Olive & Cheese Bites.webp', 'desc': 'Skewers of olives and cheese', 'price': '₹70'},
                {'name': 'Ham Croquettes', 'image': 'webpage/Ham Croquettes.webp', 'desc': 'Creamy ham-filled bites', 'price': '₹70'},
            ]
        },
        'Mexican': {
            'Starters': [
                {'name': 'Nachos with Cheese', 'image': 'webpage/Nachos with Cheese.jpeg', 'desc': 'Crunchy chips topped with melted cheese', 'price': '₹150'},
                {'name': 'Chicken Quesadilla', 'image': 'webpage/Chicken Quesadilla.jpeg', 'desc': 'Grilled tortilla filled with cheesy chicken', 'price': '₹30'},
                {'name': 'Guacamole & Chips', 'image': 'webpage/Guacamole & Chips.jpeg', 'desc': 'Avocado dip with crispy tortilla chips', 'price': '₹40'},
                {'name': 'Elote (Grilled Corn)', 'image': 'webpage/Elote.webp', 'desc': 'Charred corn with cheese & spices', 'price': '₹40'},
                {'name': 'Jalapeño Poppers', 'image': 'webpage/Jalapeño Poppers.jpeg', 'desc': 'Stuffed and fried spicy jalapeños', 'price': '₹40'},
                {'name': 'Ceviche', 'image': 'webpage/Ceviche.webp', 'desc': 'Marinated seafood with lime and herbs', 'price': '₹40'},
                {'name': 'Tostadas', 'image': 'webpage/Tostadas.webp', 'desc': 'Crispy tortillas with various toppings', 'price': '₹40'},
                {'name': 'Fajita Veggies', 'image': 'webpage/Fajita Veggies.webp', 'desc': 'Sautéed bell peppers and onions', 'price': '₹40'},
                {'name': 'Chicken Empanadas', 'image': 'webpage/Chicken Empanadas.webp', 'desc': 'Pastry pockets with spiced chicken', 'price': '₹40'},
                {'name': 'Refried Bean Dip', 'image': 'webpage/Refried Bean Dip.webp', 'desc': 'Creamy bean mash served warm', 'price': '₹40'},
            ],
            'Main Course': [
                {'name': 'Tacos (Soft/Hard)', 'image': 'webpage/Tacos.webp', 'desc': 'Corn or flour shells with assorted fillings', 'price': '₹250'},
                {'name': 'Enchiladas', 'image': 'webpage/Enchiladas.webp', 'desc': 'Rolled tortillas baked in sauce', 'price': '₹250'},
                {'name': 'Burrito Bowl', 'image': 'webpage/Burrito Bowl.webp', 'desc': 'Rice, beans, veggies, and meat in a bowl', 'price': '₹250'},
                {'name': 'Chimichangas', 'image': 'webpage/Chimichangas.webp', 'desc': 'Fried stuffed tortilla wraps', 'price': '₹250'},
                {'name': 'Chiles Rellenos', 'image': 'webpage/Chiles Rellenos.webp', 'desc': 'Cheese or meat-stuffed chilies', 'price': '₹250'},
                {'name': 'Tamales', 'image': 'webpage/Tamales.webp', 'desc': 'Corn dough filled & steamed in corn husks', 'price': '₹250'},
                {'name': 'Chicken Tinga', 'image': 'webpage/Chicken Tinga.webp', 'desc': 'Shredded chicken in smoky sauce', 'price': '₹250'},
                {'name': 'Carnitas', 'image': 'webpage/Carnitas.webp', 'desc': 'Slow-cooked crispy pork', 'price': '₹250'},
                {'name': 'Beef Barbacoa', 'image': 'webpage/Beef Barbacoa.webp', 'desc': 'Tender beef in rich spices', 'price': '₹250'},
                {'name': 'Quesabirria Tacos', 'image': 'webpage/Quesabirria Tacos.webp', 'desc': 'Cheesy beef tacos served with broth', 'price': '₹250'},
            ],
            'Sides': [
                {'name': 'Mexican Rice', 'image': 'webpage/Mexican Rice.webp', 'desc': 'Fluffy tomato-flavored rice', 'price': '₹50'},
                {'name': 'Refried Beans', 'image': 'webpage/Refried Beans.webp', 'desc': 'Mashed and sautéed pinto beans', 'price': '₹50'},
                {'name': 'Corn Salad', 'image': 'webpage/Corn Salad.webp', 'desc': 'Fresh corn with herbs and cheese', 'price': '₹50'},
                {'name': 'Black Beans', 'image': 'webpage/Black Beans.webp', 'desc': 'Cooked and spiced whole black beans', 'price': '₹50'},
                {'name': 'Salsa Roja', 'image': 'webpage/Salsa Roja.webp', 'desc': 'Classic red tomato salsa', 'price': '₹50'},
                {'name': 'Pico de Gallo', 'image': 'webpage/Pico de Gallo.webp', 'desc': 'Fresh tomato-onion-cilantro mix', 'price': '₹50'},
                {'name': 'Sour Cream', 'image': 'webpage/Sour Cream.webp', 'desc': 'Tangy cream dip', 'price': '₹50'},
                {'name': 'Avocado Slices', 'image': 'webpage/Avocado Slices.webp', 'desc': 'Freshly sliced ripe avocados', 'price': '₹50'},
                {'name': 'Cheese Dip', 'image': 'webpage/Cheese Dip.webp', 'desc': 'Melted cheesy sauce', 'price': '₹50'},
                {'name': 'Tortilla Chips', 'image': 'webpage/Tortilla Chips.webp', 'desc': 'Crunchy triangle corn chips', 'price': '₹50'},
            ],
            'Drinks': [
                {'name': 'Horchata', 'image': 'webpage/Horchata.webp', 'desc': 'Sweet rice-milk drink with cinnamon', 'price': '₹20'},
                {'name': 'Agua Fresca', 'image': 'webpage/Agua Fresca.webp', 'desc': 'Refreshing fruit-infused water', 'price': '₹20'},
                {'name': 'Margarita (Mocktail/Cocktail)', 'image': 'webpage/Margarita.webp', 'desc': 'Lime-based zesty drink', 'price': '₹20'},
                {'name': 'Mexican Hot Chocolate', 'image': 'webpage/Mexican Hot Chocolate.webp', 'desc': 'Cinnamon-flavored thick cocoa', 'price': '₹20'},
            ],
            'Desserts': [
                {'name': 'Churros', 'image': 'webpage/Churros.webp', 'desc': 'Fried dough sticks rolled in sugar', 'price': '₹60'},
                {'name': 'Tres Leches Cake', 'image': 'webpage/Tres Leches Cake.webp', 'desc': 'Soft cake soaked in 3 kinds of milk', 'price': '₹60'},
                {'name': 'Flan', 'image': 'webpage/Flan.webp', 'desc': 'Creamy caramel custard', 'price': '₹60'},
                {'name': 'Sopapilla', 'image': 'webpage/Sopapilla.webp', 'desc': 'Puffy fried dough with sugar & honey', 'price': '₹60'},
                {'name': 'Arroz con Leche', 'image': 'webpage/Arroz con Leche.webp', 'desc': 'Creamy rice pudding', 'price': '₹60'},
                {'name': 'Cajeta', 'image': 'webpage/Cajeta.webp', 'desc': 'Goat milk caramel spread', 'price': '₹60'},
                {'name': 'Buñuelos', 'image': 'webpage/Buñuelos.webp', 'desc': 'Crispy sweet fritters', 'price': '₹60'},
                {'name': 'Mexican Wedding Cookies', 'image': 'webpage/Mexican Wedding Cookies.webp', 'desc': 'Buttery nutty sugar-dusted cookies', 'price': '₹60'},
                {'name': 'Pan Dulce', 'image': 'webpage/Pan Dulce.webp', 'desc': 'Colorful sweet bread rolls', 'price': '₹60'},
                {'name': 'Chocolate Tamales', 'image': 'webpage/Chocolate Tamales.webp', 'desc': 'Sweet tamales with chocolate filling', 'price': '₹60'},
            ],
            'Snacks / Street Style': [
                {'name': 'Tortilla Wraps', 'image': 'webpage/Tortilla Wraps.webp', 'desc': 'Rolled tortillas with veggie or meat fillings', 'price': '₹70'},
                {'name': 'Mini Tacos', 'image': 'webpage/Mini Tacos.webp', 'desc': 'Small-sized tacos with assorted fillings', 'price': '₹70'},
                {'name': 'Corn Nacho Bites', 'image': 'webpage/Corn Nacho Bites.webp', 'desc': 'Bite-sized nacho chips with toppings', 'price': '₹70'},
                {'name': 'Queso Fundido', 'image': 'webpage/Queso Fundido.webp', 'desc': 'Gooey cheese dip with spicy topping', 'price': '₹70'},
                {'name': 'Chicken Mini Burrito', 'image': 'webpage/Chicken Mini Burrito.webp', 'desc': 'Mini flour wrap with spiced chicken', 'price': '₹70'},
            ],
        },
    }

    all_items = []
    for cuisine_name, categories in cuisines.items():
        for category_name, items in categories.items():
            all_items.extend(items)

    random.shuffle(all_items)
        


    return render(request, 'webpage/all_cuisine.html', {'items': all_items})
