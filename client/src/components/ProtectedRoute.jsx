import React from "react";
import { Outlet, Navigate, useNavigate } from "react-router-dom";
import Cookies from "js-cookie";
import { jwtDecode } from "jwt-decode";
// import LogoutBtn from "../api/LogoutBtn";
const ProtectedRoute = () => {
  const jwt = Cookies.get("access_token");
  const navigate = useNavigate();
  // const refresh = Cookies.get("refresh_token");

  if (jwt !== undefined) {
    const jwtData = jwtDecode(jwt);
    // console.log(jwtData);
    const expiry = jwtData.exp * 1000 < Date.now();
    // console.log(jwt, expiry);

    // // const expiryInMilliSeconds = expiry * 1000
    if (expiry) {
      Cookies.remove("access_token");
      Cookies.remove("refresh_token");
      navigate("/login");
    }
  }

  return jwt ? <Outlet /> : <Navigate to="/login" />;
};

export default ProtectedRoute;
