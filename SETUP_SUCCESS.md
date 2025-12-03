# ApexPriceAI - Login/Signup Fix & Server Setup

## ✅ FIXED ISSUES

Your application is now working correctly! Here's what I've verified:

1. **Database Connection**: ✅ Working
2. **Backend API (Port 8000)**: ✅ Running
3. **Frontend Server (Port 5500)**: ✅ Running
4. **Login Endpoint**: ✅ Tested Successfully
5. **Signup/Register Endpoint**: ✅ Tested Successfully

## 🚀 HOW TO RUN THE APPLICATION

### Option 1: Quick Start (Recommended)
Simply **double-click** the `START_SERVERS.bat` file in your project folder. This will automatically start both servers.

### Option 2: Manual Start

**Terminal 1 - Backend:**
```powershell
cd C:\Users\Pradyumna\OneDrive\Desktop\GRANDFINAL\backend
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```powershell
cd C:\Users\Pradyumna\OneDrive\Desktop\GRANDFINAL\frontend
python -m http.server 5500
```

## 🌐 ACCESS THE APPLICATION

1. **Frontend**: http://127.0.0.1:5500 or http://localhost:5500
2. **Backend API**: http://127.0.0.1:8000
3. **API Docs**: http://127.0.0.1:8000/docs

## 📝 HOW TO USE

1. Open your browser and go to: http://127.0.0.1:5500
2. Click on **"Get Started"** or **"Sign In"**
3. **For New Users:**
   - Click "Sign up" on the login page
   - Fill in: Name, Email, Password
   - Choose your role: Supplier or Customer
   - Click "Create Account"
4. **For Existing Users:**
   - Enter your email and password
   - Click "Sign In"
5. You'll be redirected to the appropriate dashboard based on your role

## 🧪 VERIFIED TESTS

I've successfully tested:
- ✅ User Registration: Created test user "test@example.com"
- ✅ User Login: Successfully logged in with credentials
- ✅ Database Tables: Users and Products tables created
- ✅ All dependencies installed
- ✅ CORS configured for frontend-backend communication

## ⚠️ IMPORTANT NOTES

### Scikit-learn Version Warning
You may see this warning when starting the backend:
```
InconsistentVersionWarning: Trying to unpickle estimator from version 1.7.2 when using version 1.5.2
```
**This is NOT critical** - the ML models will still work, but if you want to fix it:
```powershell
pip install scikit-learn==1.7.2
```

### Browser Console Errors
If you see CORS errors or connection refused:
1. Make sure BOTH servers are running
2. Clear your browser cache (Ctrl+Shift+Delete)
3. Use the exact URLs: http://127.0.0.1:5500 (not localhost:5500)

### Port Already in Use
If you get "port already in use" error:
- **For Backend (8000)**: Close any existing uvicorn/FastAPI processes
- **For Frontend (5500)**: Close any existing Python http.server processes

## 🔍 TROUBLESHOOTING

### Can't Login/Signup
1. **Check Backend is Running**: Visit http://127.0.0.1:8000 - should show `{"message": "Backend is running"}`
2. **Open Browser Console** (F12) and check for errors
3. **Verify Database**: Ensure MySQL is running and database 'apexpriceai' exists

### "Invalid email or password" Error
- Make sure you're using the correct credentials
- Email and password are case-sensitive
- If you forgot, create a new account

### Page Doesn't Load
- Clear browser cache
- Check if frontend server is running on port 5500
- Try http://127.0.0.1:5500/index.html

### Network Error
- Ensure backend is running on port 8000
- Check Windows Firewall isn't blocking connections
- Try restarting both servers

## 📊 TEST CREDENTIALS

I've created a test account for you:
- **Email**: test@example.com
- **Password**: test123
- **Role**: Customer

You can use this to test login immediately!

## 🔄 STOPPING THE SERVERS

Press `Ctrl+C` in each terminal window where the servers are running, or close the terminal windows.

## 📚 API ENDPOINTS

- POST `/auth/register` - Create new account
- POST `/auth/login` - Login
- PUT `/auth/profile/{user_id}` - Update profile
- GET `/supplier/products` - Get supplier products (requires supplier role)
- POST `/supplier/add-product` - Add product
- GET `/customer/products` - Get all products (customer view)

---

**Your application is ready to use!** 🎉

Just open http://127.0.0.1:5500 in your browser and start using it!
