import React, { useState } from "react";
import Cookies from "js-cookie";
import { useNavigate } from "react-router-dom";
const Login = () => {
  const [userData, setUserData] = useState({ username: "", password: "" });
  const [showPwd, setShowPwd] = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);
  const navigate = useNavigate();
  const handleLogin = async (e) => {
    e.preventDefault();

    // Dummy fetch — replace with actual login API call
    try {
      const response = await fetch("http://127.0.0.1:8000/login/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(userData),
      });

      const data = await response.json();
      if (response.ok) {
        setMessage("Login successful!");
        setIsError(false);
        Cookies.set("access_token", data.access);
        Cookies.set("refresh_token", data.refresh);
        navigate("/");
        // Redirect or update app state here
      } else {
        setMessage(data.detail || "Login failed.");
        setIsError(true);
      }
    } catch (err) {
      setMessage("Something went wrong.", err);
      setIsError(true);
    }
  };
  const handleInput = (e) => {
    const { value, name } = e.target;
    setUserData((prev) => ({ ...prev, [name]: value }));
  };
  //   console.log(userData);
  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center px-4">
      <div className="max-w-md w-full bg-white p-8 rounded-2xl shadow-md">
        <h2 className="text-2xl font-bold text-center mb-4">
          🔐 YourBrand Login
        </h2>

        {message && (
          <div
            className={`p-2 mb-4 rounded text-sm ${
              isError
                ? "bg-red-100 text-red-600"
                : "bg-green-100 text-green-700"
            }`}
          >
            {message}
          </div>
        )}

        <form onSubmit={handleLogin} className="space-y-4">
          <div>
            <label className="block text-sm font-medium">Name</label>
            <input
              type="text"
              required
              name="username"
              className="w-full mt-1 p-2 border border-gray-300 rounded"
              value={userData.username}
              onChange={handleInput}
              placeholder="username"
            />
          </div>

          <div>
            <label className="block text-sm font-medium">Password</label>
            <div className="relative">
              <input
                type={showPwd ? "text" : "password"}
                required
                name="password"
                className="w-full mt-1 p-2 border border-gray-300 rounded"
                value={userData.password}
                onChange={handleInput}
                placeholder="••••••••"
              />
              <button
                type="button"
                onClick={() => setShowPwd(!showPwd)}
                className="absolute inset-y-0 right-2 px-2 text-sm text-blue-600"
              >
                {showPwd ? "Hide" : "Show"}
              </button>
            </div>
          </div>

          <div className="flex items-center justify-between">
            <label className="flex items-center space-x-2 text-sm">
              <input
                type="checkbox"
                checked={rememberMe}
                onChange={() => setRememberMe(!rememberMe)}
              />
              <span>Remember me</span>
            </label>
            <a
              href="/forgot-password"
              className="text-sm text-blue-600 hover:underline"
            >
              Forgot password?
            </a>
          </div>

          <button
            type="submit"
            className="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700"
          >
            Login
          </button>
        </form>

        {/* <div className="mt-6 text-center">
          <p className="text-sm text-gray-600">OR</p>
          <button className="mt-2 w-full border border-gray-300 py-2 rounded hover:bg-gray-100">
            <span role="img" aria-label="google" className="mr-2">
              🔵
            </span>{" "}
            Continue with Google
          </button>
        </div> */}

        <div className="mt-6 text-sm text-center">
          Don’t have an account?{" "}
          <a href="/register" className="text-blue-600 hover:underline">
            Register
          </a>
        </div>
      </div>
    </div>
  );
};

export default Login;
