// // static/firebase-config.js
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.5/firebase-app.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/10.12.5/firebase-auth.js";
const firebaseConfig = {
  // apiKey: "YOUR_API_KEY",
  // authDomain: "YOUR_PROJECT.firebaseapp.com",
  // projectId: "YOUR_PROJECT_ID",
  // appId: "YOUR_APP_ID",
  apiKey: "AIzaSyDvL9lBBoivtpLC6jzpafVqtjSJxTcEREk",
  authDomain: "chatlincoln-85631.firebaseapp.com",
  projectId: "chatlincoln-85631",
  storageBucket: "chatlincoln-85631.firebasestorage.app",
  messagingSenderId: "817137967907",
  appId: "1:817137967907:web:42ab9ccc39aaeeda482296",
  measurementId: "G-42HMW31CY0"
};

export const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);


