from django.shortcuts import render
from joblib import load

# โหลดโมเดล
model = load(r'C:\Users\LAB9210\Desktop\Natsuda_nextjs\predicting-house-price\kchouse_model.pkl')

def predictor(request):
    if request.method == 'POST':
        try:
            # ดึงค่าจากฟอร์ม และแปลงเป็น float
            sqft_lot15 = float(request.POST['sqft_lot15'])
            sqft_living15 = float(request.POST['sqft_living15'])
            long = float(request.POST['long'])
            lat = float(request.POST['lat'])
            zipcode = float(request.POST['zipcode'])
            yr_built = float(request.POST['yr_built'])
            sqft_above = float(request.POST['sqft_above'])
            grade = float(request.POST['grade'])
            condition = float(request.POST['condition'])
            floors = float(request.POST['floors'])
            sqft_lot = float(request.POST['sqft_lot'])
            sqft_living = float(request.POST['sqft_living'])
            bathrooms = float(request.POST['bathrooms'])
            bedrooms = float(request.POST['bedrooms'])

            # ทำนายผล
            y_pred = model.predict([[
                sqft_lot15, sqft_living15, long, lat, zipcode,
                yr_built, sqft_above, grade, condition, floors,
                sqft_lot, sqft_living, bathrooms, bedrooms
            ]]).round(2)

            return render(request, 'result.html', {'result': y_pred[0]})
        
        except Exception as e:
            return render(request, 'result.html', {'result': f'เกิดข้อผิดพลาด: {e}'})
    
    return render(request, 'form.html')