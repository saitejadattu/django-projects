import React from "react";
import Cookies from "js-cookie";
import { useNavigate } from "react-router-dom";
import { LogOut } from "lucide-react";
const LogoutBtn = () => {
  const navigate = useNavigate();
  const jwt = Cookies.get("access_token");
  const refresh = Cookies.get("refresh_token");
  const handleLogout = () => {
    const logoutView = async () => {
      const options = {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${jwt}`,
        },
        body: JSON.stringify({ refresh }),
      };
      const response = await fetch("http://127.0.0.1:8000/logout/", options);
      if (response.ok) {
        Cookies.remove("access_token");
        Cookies.remove("refresh_token");
        navigate("/login");
      }
    };
    logoutView();
  };
  return (
    <div>
      <button
        onClick={handleLogout}
        className="flex items-center space-x-2 px-3 py-2 w-full text-sm text-red-600 hover:bg-red-50 rounded-md"
      >
        <LogOut size={18} />
        <span>Logout</span>
      </button>
    </div>
  );
};

export default LogoutBtn;
