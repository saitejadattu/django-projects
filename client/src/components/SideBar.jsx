import React from "react";
import { LayoutDashboard, Users, Activity, Tag, Bot } from "lucide-react";
import Cookies from "js-cookie";
import { jwtDecode } from "jwt-decode";
import LogoutBtn from "../api/LogoutBtn";
const Sidebar = (props) => {
  const navItems = [
    {
      label: "Dashboard",
      icon: <LayoutDashboard size={18} />,
    },
    { label: "Contacts", icon: <Users size={18} /> },
    { label: "Activities", icon: <Activity size={18} /> },
    { label: "Tags", icon: <Tag size={18} /> },
    { label: "AI Assistant", icon: <Bot size={18} /> },
  ];
  const { sendTab } = props;
  const jwt = Cookies.get("access_token");
  //   console.log(jwt);

  const userData = jwtDecode(jwt);
  // console.log(`http://127.0.0.1:8000${userData.profile_pic}`);
  const handelTab = (e) => {
    sendTab(e);
  };
  return (
    <div className="min-h-screen w-64 bg-white shadow-md flex flex-col justify-between p-4">
      {/* Top section */}
      <div>
        {/* Profile */}
        <div className="flex flex-col items-center text-center mb-8">
          <img
            src={`http://127.0.0.1:8000/${userData.profile_pic}`}
            alt="User Avatar"
            className="w-16 h-16 rounded-full mb-2"
          />
          <h4 className="text-md font-semibold">{userData.username}</h4>
          <p className="text-sm text-gray-500">{userData.email}</p>
        </div>
        {/* Navigation */}
        <nav className="space-y-2">
          {navItems.map((item, idx) => (
            <a
              key={idx}
              // href={item.href}
              onClick={() => handelTab(item.label)}
              className="flex items-center space-x-2 px-3 py-2 rounded-md text-sm text-gray-700 hover:bg-gray-100"
            >
              <span>{item.icon}</span>
              <span>{item.label}</span>
            </a>
          ))}
        </nav>
      </div>

      {/* Bottom logout */}
      <div className="mt-6">
        <LogoutBtn />
      </div>
    </div>
  );
};

export default Sidebar;
