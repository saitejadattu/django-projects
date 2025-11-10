import React, { useState } from "react";
import { Bell, ChevronDown, Settings, User } from "lucide-react";
import Cookies from "js-cookie";
import { jwtDecode } from "jwt-decode";
import LogoutBtn from "../api/LogoutBtn";
const TopNavBar = () => {
  const [showDropdown, setShowDropdown] = useState(false);
  const jwt = Cookies.get("access_token");
  const userData = jwtDecode(jwt);
  

  return (
    <div className="bg-white shadow px-6 py-3 flex items-center justify-between">
      {/* Search */}
      <input
        type="text"
        placeholder="Search..."
        className="w-1/2 px-4 py-2 border border-gray-300 rounded-md text-sm"
      />

      {/* Right section */}
      <div className="flex items-center space-x-4 relative">
        <button  className="p-2 hover:bg-gray-100 rounded-full">
          <Bell size={20} />
        </button>

        <div className="relative">
          <button
            onClick={() => setShowDropdown(!showDropdown)}
            className="flex items-center space-x-2 px-3 py-2 hover:bg-gray-100 rounded"
          >
            <img
              src={`http://127.0.0.1:8000${userData.profile_pic}`}
              className="h-8 w-8 rounded-full"
              alt="avatar"
            />
            <ChevronDown size={16} />
          </button>

          {showDropdown && (
            <div className="absolute right-0 mt-2 w-48 bg-white border rounded shadow z-50">
              <a
                href="/profile"
                className="flex items-center px-4 py-2 text-sm hover:bg-gray-100"
              >
                <User size={16} className="mr-2" /> Profile
              </a>
              <a
                href="/settings"
                className="flex items-center px-4 py-2 text-sm hover:bg-gray-100"
              >
                <Settings size={16} className="mr-2" /> Settings
              </a>
              <LogoutBtn />
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default TopNavBar;
