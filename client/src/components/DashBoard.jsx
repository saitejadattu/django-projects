import React, { useEffect, useState } from "react";
import Sidebar from "./SideBar";
import TopNavBar from "./TopNavBar";
import Cookies from "js-cookie";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  Legend,
} from "recharts";
import { FaUsers, FaTags, FaChartLine } from "react-icons/fa";
import Skeleton from "react-loading-skeleton";
import "react-loading-skeleton/dist/skeleton.css";

const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042"];

const DashBoard = () => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const jwt = Cookies.get("access_token");

  const fetchData = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/dashboard-summary/",
        {
          method: "GET",
          headers: { Authorization: `Bearer ${jwt}` },
        }
      );
      const json = await response.json();
      setData(json);
    } catch (err) {
      console.error("Dashboard fetch failed:", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  const convertObjToArray = (obj) =>
    Object.entries(obj).map(([key, value]) => ({ name: key, value }));

  const barData = data ? convertObjToArray(data.contacts_by_company) : [];
  const lineData = data
    ? Object.entries(data.activities_timeline).map(([date, count]) => ({
        date,
        count,
      }))
    : [];
  const pieData = data ? convertObjToArray(data.tag_distribution) : [];

  return (
    <>
      {/* Summary Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mb-10">
        {[1, 2, 3, 4].map((card, idx) => (
          <div
            key={idx}
            className="bg-white p-4 rounded-xl shadow flex items-center gap-4"
          >
            {idx === 0 && <FaUsers className="text-blue-600 text-2xl" />}
            {idx === 1 && <FaChartLine className="text-green-600 text-2xl" />}
            {idx === 2 && <FaChartLine className="text-purple-600 text-2xl" />}
            {idx === 3 && <FaTags className="text-orange-500 text-2xl" />}
            <div>
              <p className="text-gray-600 text-sm">
                {
                  [
                    "Total Contacts",
                    "New This Week",
                    "Total Activities",
                    "Active Tags",
                  ][idx]
                }
              </p>
              <p className="text-xl font-bold">
                {loading ? (
                  <Skeleton width={40} />
                ) : (
                  [
                    data.total_contacts,
                    data.new_contacts_this_week,
                    data.total_activities,
                    data.active_tags,
                  ][idx]
                )}
              </p>
            </div>
          </div>
        ))}
      </div>

      {/* Charts Section */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Contacts by Company */}
        <div className="bg-white p-4 rounded-xl shadow">
          <h2 className="text-md font-semibold mb-4">Contacts by Company</h2>
          {loading ? (
            <Skeleton height={250} />
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <BarChart data={barData}>
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="value" fill="#8884d8" />
              </BarChart>
            </ResponsiveContainer>
          )}
        </div>

        {/* Activities Timeline */}
        <div className="bg-white p-4 rounded-xl shadow">
          <h2 className="text-md font-semibold mb-4">Activities Timeline</h2>
          {loading ? (
            <Skeleton height={250} />
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={lineData}>
                <XAxis dataKey="date" />
                <YAxis />
                <Tooltip />
                <Line type="monotone" dataKey="count" stroke="#82ca9d" />
              </LineChart>
            </ResponsiveContainer>
          )}
        </div>

        {/* Tag Distribution */}
        <div className="bg-white p-4 rounded-xl shadow">
          <h2 className="text-md font-semibold mb-4">Tag Distribution</h2>
          {loading ? (
            <Skeleton height={250} />
          ) : (
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie
                  data={pieData}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  outerRadius={80}
                  fill="#8884d8"
                  label
                >
                  {pieData.map((_, index) => (
                    <Cell
                      key={`cell-${index}`}
                      fill={COLORS[index % COLORS.length]}
                    />
                  ))}
                </Pie>
                <Legend />
              </PieChart>
            </ResponsiveContainer>
          )}
        </div>
      </div>
    </>
  );
};

export default DashBoard;
