import React, { useState } from "react";
import Cookies from "js-cookie";
import { jwtDecode } from "jwt-decode";

const ProfilePage = () => {
  const jwt = Cookies.get("access_token");
  const userData = jwtDecode(jwt);

  const [displayName, setDisplayName] = useState(userData.username);
  const [avatar, setAvatar] = useState(null);
  const [avatarPreview, setAvatarPreview] = useState(
    `http://127.0.0.1:8000/${userData.profile_pic}`
  );
  const [password, setPassword] = useState("");

  // Handle avatar file change
  const handleAvatarChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setAvatar(file);
      setAvatarPreview(URL.createObjectURL(file));
    }
  };

  // Save changes
  const handleSave = async () => {
    const formData = new FormData();
    formData.append("username", displayName);
    if (avatar) formData.append("profile_pic", avatar);
    if (password) formData.append("password", password);

    const response = await fetch("http://127.0.0.1:8000/api/user/update/", {
      method: "PUT",
      headers: {
        Authorization: `Bearer ${jwt}`,
      },
      body: formData,
    });

    const result = await response.json();
    console.log(result);
    alert("Profile updated!");
  };

  return (
    <div className="max-w-xl mx-auto mt-10 p-6 bg-white shadow rounded">
      <h2 className="text-2xl font-semibold mb-6 text-center">User Profile</h2>

      {/* Avatar Upload */}
      <div className="flex flex-col items-center mb-6">
        <img
          src={avatarPreview}
          alt="Avatar"
          className="w-24 h-24 rounded-full object-cover mb-2"
        />
        <input type="file" accept="image/*" onChange={handleAvatarChange} />
      </div>

      {/* Profile Form */}
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium mb-1">Display Name</label>
          <input
            type="text"
            value={displayName}
            onChange={(e) => setDisplayName(e.target.value)}
            className="w-full border border-gray-300 px-3 py-2 rounded"
          />
        </div>

        <div>
          <label className="block text-sm font-medium mb-1">Email</label>
          <input
            type="email"
            value={userData.email}
            readOnly
            className="w-full bg-gray-100 border border-gray-300 px-3 py-2 rounded"
          />
        </div>

        {/* Optional Password Update */}
        <div>
          <label className="block text-sm font-medium mb-1">New Password</label>
          <input
            type="password"
            value={password}
            placeholder="Leave blank to keep current password"
            onChange={(e) => setPassword(e.target.value)}
            className="w-full border border-gray-300 px-3 py-2 rounded"
          />
        </div>
      </div>

      {/* Save Button */}
      <div className="mt-6 text-center">
        <button
          onClick={handleSave}
          className="bg-blue-600 text-white px-6 py-2 rounded hover:bg-blue-700"
        >
          Save Changes
        </button>
      </div>
    </div>
  );
};

export default ProfilePage;
