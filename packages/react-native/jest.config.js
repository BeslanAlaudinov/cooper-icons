module.exports = {
  preset: "@react-native/jest-preset",
  transformIgnorePatterns: [
    "node_modules/(?!((jest-)?react-native|@react-native(-community)?|react-native-svg|css-select|css-what|domutils|domhandler|domelementtype|dom-serializer|entities|nth-check|boolbase)/)",
    "<rootDir>/icons/"
  ]
}
