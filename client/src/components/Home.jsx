import React, { useState } from "react";
import Sidebar from "./SideBar";
import TopNavBar from "./TopNavBar";
import DashBoard from "./DashBoard";
import ProfilePage from "./Profile";

const Home = () => {
  const [activeTab, setActiveTab] = useState("Dashboard");
  const sendTab = (e) => {
    setActiveTab(e);
  };
  console.log(activeTab)
  return (
    <div className="flex min-h-screen">
      <Sidebar sendTab={sendTab} />
      <div className="flex-1 flex flex-col">
        <TopNavBar  />
        <main className="flex-1 p-6 bg-gray-50">
          <h1 className="text-2xl font-semibold mb-6">
            Welcome to the Dashboard
          </h1>
          {activeTab === "Dashboard" && <DashBoard />}
          {activeTab === "Activities" && <ProfilePage />}
          {activeTab === "Dashboard" && <DashBoard />}
          {activeTab === "Dashboard" && <DashBoard />}
          {activeTab === "Dashboard" && <DashBoard />}
        </main>
      </div>
    </div>
  );
};

export default Home;
