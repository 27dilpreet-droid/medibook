// ============================================================
// firebase-config.js — MediBook Firebase Setup
// Replace the firebaseConfig values with your own from:
// Firebase Console → Project Settings → Your Apps → Web App
// ============================================================

const firebaseConfig = {
  apiKey: "AIzaSyAJ2WzNrUPNsDr-Q94ootx3yHWc__qo6Qs",
  authDomain: "medibook-f9186.firebaseapp.com",
  projectId: "medibook-f9186",
  storageBucket: "medibook-f9186.firebasestorage.app",
  messagingSenderId: "376596982636",
  appId: "1:376596982636:web:7202117b2a66b9259ea149"
};

firebase.initializeApp(firebaseConfig);
const auth = firebase.auth();
const db = firebase.firestore();
