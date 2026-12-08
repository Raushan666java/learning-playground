import React, { useEffect, useState } from "react";
import {
  ActivityIndicator,
  Button,
  FlatList,
  Linking,
  Platform,
  SafeAreaView,
  StyleSheet,
  Text,
  TextInput,
  TouchableOpacity,
  View,
} from "react-native";
import { WebView } from "react-native-webview";

const base = (
  process.env.EXPO_PUBLIC_STUDIO_URL ||
  (Platform.OS === "android"
    ? "http://10.0.2.2:3028/"
    : "http://127.0.0.1:3028/")
).replace(/\/?$/, "/");

export default function Studio() {
  const [courses, setCourses] = useState([]);
  const [filter, setFilter] = useState("");
  const [route, setRoute] = useState("");
  const [error, setError] = useState("");
  const [attempt, retry] = useState(0);
  useEffect(() => {
    const controller = new AbortController();
    fetch(base + "data/catalog.json", { signal: controller.signal })
      .then(async (response) => {
        if (!response.ok) throw Error("Library unavailable.");
        return response.json();
      })
      .then(setCourses)
      .catch(() => {
        if (!controller.signal.aborted)
          setError("Could not reach the LMS server.");
      });
    return () => controller.abort();
  }, [attempt]);
  if (route)
    return (
      <SafeAreaView style={styles.screen}>
        <Button title="Back to library" onPress={() => setRoute("")} />
        <WebView
          source={{ uri: base + "#" + route }}
          sharedCookiesEnabled
          javaScriptEnabled
          domStorageEnabled
          onShouldStartLoadWithRequest={(request) => {
            if (
              request.isTopFrame === false ||
              request.url === "about:blank" ||
              request.url.startsWith(base)
            )
              return true;
            if (request.url.startsWith("https://"))
              void Linking.openURL(request.url);
            return false;
          }}
        />
      </SafeAreaView>
    );
  return (
    <SafeAreaView style={styles.screen}>
      <View style={styles.pad}>
        <Text style={styles.title}>Course library</Text>
        <TextInput
          accessibilityLabel="Search courses"
          placeholder="Search courses"
          value={filter}
          onChangeText={setFilter}
          style={styles.search}
        />
        <Button
          title="My learning dashboard"
          onPress={() => setRoute("home")}
        />
      </View>
      {error ? (
        <View style={styles.pad}>
          <Text>{error}</Text>
          <Button
            title="Retry"
            onPress={() => {
              setError("");
              retry(attempt + 1);
            }}
          />
        </View>
      ) : courses.length === 0 ? (
        <ActivityIndicator />
      ) : (
        <FlatList
          data={courses.filter((c) =>
            c.title.toLowerCase().includes(filter.trim().toLowerCase()),
          )}
          keyExtractor={(item) => item.id}
          renderItem={({ item }) => (
            <TouchableOpacity
              accessibilityRole="button"
              style={styles.card}
              onPress={() => setRoute("course/" + encodeURIComponent(item.id))}
            >
              <Text style={styles.name}>{item.title}</Text>
              <Text>{item.chapters.length} chapters</Text>
            </TouchableOpacity>
          )}
        />
      )}
    </SafeAreaView>
  );
}
const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: "#f6f6f1" },
  pad: { padding: 20, gap: 12 },
  title: { fontSize: 34, fontWeight: "700", color: "#163b39" },
  search: {
    borderWidth: 1,
    borderColor: "#8b9991",
    borderRadius: 8,
    padding: 12,
  },
  card: {
    marginHorizontal: 16,
    marginBottom: 8,
    backgroundColor: "white",
    padding: 16,
    borderRadius: 12,
  },
  name: { fontSize: 18, fontWeight: "600", color: "#163b39" },
});
