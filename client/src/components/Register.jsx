import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
const Register = () => {
  const [userData, setUserData] = useState({
    username: "",
    email: "",
    password: "",
    confirmPassword: "",
    profile_pic: "",
  });
  const [showPwd, setShowPwd] = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [message, setMessage] = useState("");
  const [isError, setIsError] = useState(false);
  const [emailError, setEmailError] = useState("");
  const [fieldErrors, setFieldErrors] = useState({});
  const passwordsMatch = userData.password === userData.confirmPassword;
  const navigate = useNavigate();
  const handleInput = (e) => {
    const { name, value } = e.target;
    if (name == "profile_pic") {
      setUserData((prev) => ({ ...prev, [name]: e.target.files[0] }));
    } else {
      setUserData((prev) => ({ ...prev, [name]: value }));
    }
    if (name === "email") {
      const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      setEmailError(emailPattern.test(value) ? "" : "Invalid email format");
    }
  };
  const handleRegister = async (e) => {
    e.preventDefault();
    setFieldErrors({});
    setMessage("");
    setIsError(false);
    const formData = new FormData();
    formData.append("username", userData.username);
    formData.append("email", userData.email);
    formData.append("password", userData.password);
    formData.append("profile_pic", userData.profile_pic);
    const options = {
      method: "POST",
      body: formData,
    };
    try {
      const response = await fetch("http://127.0.0.1:8000/register/", options);
      const data = await response.json();
      if (response.ok) {
        setMessage("Registered successfully! Redirecting to login...");
        setIsError(false);
        setTimeout(() => {
          navigate("/login");
        }, 3000);
      } else {
        setFieldErrors(data);
        setIsError(true);
      }
    } catch (error) {
      setMessage("Network error. Please try again later.");
      setIsError(true);
      console.error("Network error:", error);
    }
  };
  // console.log(userData);
  return (
    <div className="min-h-screen bg-gray-100 flex items-center justify-center px-4">
      <div className="max-w-md w-full bg-white p-8 rounded-2xl shadow-md">
        <h2 className="text-2xl font-bold text-center mb-4">📝 Register</h2>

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

        <form onSubmit={handleRegister} className="space-y-4">
          <div>
            <label className="block text-sm font-medium">Username</label>
            <input
              type="text"
              name="username"
              required
              className="w-full mt-1 p-2 border border-gray-300 rounded"
              value={userData.username}
              onChange={handleInput}
              placeholder="Enter username"
            />
          </div>
          <div>
            <label className="block text-sm font-medium">Email</label>
            <div className="relative">
              <input
                type="email"
                name="email"
                required
                className={`w-full mt-1 p-2 border ${
                  emailError ? "border-red-500" : "border-gray-300"
                } rounded`}
                value={userData.email}
                onChange={handleInput}
                placeholder="email@example.com"
              />
            </div>
            {emailError && (
              <p className="text-xs text-red-500 mt-1">{emailError}</p>
            )}
          </div>

          <div>
            <label className="block text-sm font-medium">Password</label>
            <div className="relative">
              <input
                type={showPwd ? "text" : "password"}
                name="password"
                required
                className={`w-full mt-1 p-2 border ${
                  !passwordsMatch && userData.confirmPassword
                    ? "border-red-500"
                    : "border-gray-300"
                } rounded`}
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

          <div>
            <label className="block text-sm font-medium">
              Confirm Password
            </label>
            <input
              type={showPwd ? "text" : "password"}
              name="confirmPassword"
              required
              className={`w-full mt-1 p-2 border ${
                !passwordsMatch && userData.confirmPassword
                  ? "border-red-500"
                  : "border-gray-300"
              } rounded`}
              value={userData.confirmPassword}
              onChange={handleInput}
              placeholder="••••••••"
            />
            {!passwordsMatch && userData.confirmPassword && (
              <p className="text-xs text-red-500 mt-1">
                Passwords do not match.
              </p>
            )}
          </div>
          <div>
            <label>Profile Pic</label>
            <input
              type="file"
              name="profile_pic"
              accept="image/*"
              onChange={handleInput}
            />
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
            disabled={!passwordsMatch}
            className={`w-full py-2 rounded text-white ${
              passwordsMatch
                ? "bg-blue-600 hover:bg-blue-700"
                : "bg-gray-400 cursor-not-allowed"
            }`}
          >
            Register
          </button>
        </form>
        <div className="mt-4">
          {fieldErrors.username && (
            <p className="text-red-600 text-sm">
              Username: {fieldErrors.username.join(", ")}
            </p>
          )}
          {fieldErrors.email && (
            <p className="text-red-600 text-sm">
              Email: {fieldErrors.email.join(", ")}
            </p>
          )}
          {fieldErrors.password && (
            <p className="text-red-600 text-sm">
              Password: {fieldErrors.password.join(", ")}
            </p>
          )}
          {fieldErrors.profile_pic && (
            <p className="text-red-600 text-sm">
              Profile Picture: {fieldErrors.profile_pic.join(", ")}
            </p>
          )}
        </div>
        <div className="mt-6 text-sm text-center">
          Already have an account?{" "}
          <a href="/login" className="text-blue-600 hover:underline">
            Login
          </a>
        </div>
      </div>
    </div>
  );
};

export default Register;
