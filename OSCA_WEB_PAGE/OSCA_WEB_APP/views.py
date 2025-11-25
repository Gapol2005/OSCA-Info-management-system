from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard_admin.html')

def Registration_Category(request):
    return render(request, 'Registration_Category.html')

def Accounts(request):
    return render(request, 'accounts.html')

def accounts_add_user(request):
    return render(request, 'accounts_add_user.html')

def Announcements(request):
    return render(request, 'Announcements.html')

def Archives(request):
    return render(request, 'Archives.html')

def Complaints(request):
    return render(request, 'Complaints.html')

def Complaints_form(request):
    return render(request, 'Complaints_form.html')

def ID_Printing(request):
    return render(request, 'ID_Printing.html')
