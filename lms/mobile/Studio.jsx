import React, { useEffect, useRef, useState } from "react";
import {
  ActivityIndicator,
  BackHandler,
  StatusBar,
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
    ? "http://10.0.2.2:3031/lms/"
    : "http://127.0.0.1:3031/lms/")
).replace(/\/?$/, "/");

export default function Studio() {
  if (Platform.OS === "android" && process.env.EXPO_PUBLIC_OFFLINE_STUDIO === "1") {
    return <OfflineStudio />;
  }
  return <ConnectedStudio />;
}

function OfflineStudio() {
  const reader = useRef(null);
  const canGoBack = useRef(false);
  const [attempt, retry] = useState(0);
  useEffect(() => {
    const subscription = BackHandler.addEventListener("hardwareBackPress", () => {
      if (!canGoBack.current) return false;
      reader.current?.goBack();
      return true;
    });
    return () => subscription.remove();
  }, []);
  const home = "file:///android_asset/journey/index.html";
  return (
    <View style={[styles.screen, { paddingTop: StatusBar.currentHeight || 0, paddingBottom: 32 }]}>
      <StatusBar barStyle="dark-content" />
      <WebView
        ref={reader}
        key={attempt}
        source={{ uri: home }}
        originWhitelist={["*"]}
        javaScriptEnabled
        domStorageEnabled
        allowFileAccess={false}
        allowFileAccessFromFileURLs={false}
        allowUniversalAccessFromFileURLs={false}
        onNavigationStateChange={state => { canGoBack.current = state.canGoBack; }}
        onShouldStartLoadWithRequest={({ url }) => {
          if (url === home || url.startsWith(home + "#") || url === "about:blank" || url === "about:srcdoc") return true;
          if (url.startsWith("https://")) void Linking.openURL(url);
          return false;
        }}
        onOpenWindow={({ nativeEvent }) => {
          if (nativeEvent.targetUrl?.startsWith("https://")) void Linking.openURL(nativeEvent.targetUrl);
        }}
        renderError={() => (
          <View style={styles.pad}>
            <Text>Could not open the offline library.</Text>
            <Button title="Reopen" onPress={() => retry(attempt + 1)} />
          </View>
        )}
      />
    </View>
  );
}

function ConnectedStudio() {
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
        <TouchableOpacity accessibilityRole="button" style={styles.nativeBack} onPress={() => setRoute("")}>
          <Text style={styles.nativeBackLabel}>← Course library</Text>
        </TouchableOpacity>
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
        <View style={styles.hero}>
          <Text style={styles.brand}>Journey Studio</Text>
          <Text accessibilityRole="header" style={styles.title}>Interview practice</Text>
          <Text style={styles.brand}>Coding · Core CS · Design · HR</Text>
          <TouchableOpacity accessibilityRole="button" style={styles.dashboard} onPress={() => setRoute("interviews")}>
            <Text style={styles.dashboardLabel}>Start a mock round →</Text>
          </TouchableOpacity>
          <TouchableOpacity accessibilityRole="button" onPress={() => setRoute("home")}>
            <Text style={styles.brand}>My study plan →</Text>
          </TouchableOpacity>
        </View>
        <TextInput
          accessibilityLabel="Search courses"
          placeholder="Search the course library"
          value={filter}
          onChangeText={setFilter}
          style={styles.search}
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
            c.title.toLowerCase().includes(filter.trim().toLowerCase()) ||
            c.chapters.some((chapter) => chapter.title.toLowerCase().includes(filter.trim().toLowerCase())),
          )}
          keyExtractor={(item) => item.id}
          ListEmptyComponent={<Text style={styles.empty}>No courses match. Try another search.</Text>}
          renderItem={({ item }) => (
            <TouchableOpacity
              accessibilityRole="button"
              style={styles.card}
              onPress={() => setRoute("course/" + encodeURIComponent(item.id))}
            >
              <Text style={styles.name}>{item.title}</Text>
              <Text style={styles.metadata}>{item.chapters.length} chapters</Text>
            </TouchableOpacity>
          )}
        />
      )}
    </SafeAreaView>
  );
}
const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: "#f8f7fc" },
  pad: { padding: 16, gap: 12 },
  hero: { backgroundColor: "#222153", borderRadius: 20, padding: 20, gap: 10 },
  brand: { fontSize: 15, color: "#e2d5ff", fontWeight: "700" },
  title: { fontSize: 34, fontWeight: "800", color: "#ffffff", letterSpacing: -1.3 },
  dashboard: { alignSelf: "flex-start", backgroundColor: "#c9fa91", paddingHorizontal: 14, paddingVertical: 10, borderRadius: 9 },
  dashboardLabel: { color: "#29204c", fontWeight: "700" },
  nativeBack: { paddingVertical: 13, paddingHorizontal: 19, backgroundColor: "#ffffff", borderBottomWidth: 1, borderColor: "#e6e2ef" },
  nativeBackLabel: { fontWeight: "700", color: "#3d2c9a" },
  search: { borderWidth: 1, borderColor: "#c8c0db", borderRadius: 12, padding: 12, backgroundColor: "#ffffff", color: "#1c1940" },
  card: { marginHorizontal: 16, marginBottom: 9, backgroundColor: "#ffffff", padding: 15, gap: 3, borderRadius: 14, borderWidth: 1, borderColor: "#e6e2ef" },
  name: { fontSize: 17, fontWeight: "700", color: "#1c1940" },
  metadata: { color: "#605e78" },
  empty: { padding: 20, color: "#605e78" },
});
