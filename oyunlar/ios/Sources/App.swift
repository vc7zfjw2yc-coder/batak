import UIKit
import WebKit

// Oyunlar (iPhone) — Okey, Pişti ve Batak tek uygulamada, internetsiz.
// Ücretsiz Apple hesabındaki 3 uygulama sınırına tek uygulama olarak sayılır.
// Oyunlar Yöneticisi: Ali Kıyak

@main
class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ application: UIApplication,
                     didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
        return true
    }

    func application(_ application: UIApplication,
                     configurationForConnecting connectingSceneSession: UISceneSession,
                     options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        let cfg = UISceneConfiguration(name: "Default", sessionRole: connectingSceneSession.role)
        cfg.delegateClass = SceneDelegate.self
        return cfg
    }
}

class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession,
               options connectionOptions: UIScene.ConnectionOptions) {
        guard let ws = scene as? UIWindowScene else { return }
        let w = UIWindow(windowScene: ws)
        w.rootViewController = GameViewController()
        w.makeKeyAndVisible()
        window = w
    }
}

class GameViewController: UIViewController, WKUIDelegate, WKNavigationDelegate, WKScriptMessageHandler {
    private var web: WKWebView!
    private let bg = UIColor(red: 0.08, green: 0.10, blue: 0.18, alpha: 1)

    override func loadView() {
        let cfg = WKWebViewConfiguration()
        cfg.allowsInlineMediaPlayback = true
        // Oyunlardaki ⏻ "Oyunu kapat" düğmesi burada ana menüye döndürür
        for name in ["okeyApp", "pistiApp", "batakApp"] {
            cfg.userContentController.add(self, name: name)
        }
        // Oyunlardaki kapatma yazılarını "Menüye dön" yap
        let js = """
        (function(){
          function fix(){
            var b=document.getElementById('bExit'); if(b){ b.title='Menüye dön'; }
            document.querySelectorAll('#box h2, #box .btn.go, .mgrid button').forEach(function(e){
              if(e.childNodes.length && /Oyunu kapat/.test(e.innerHTML)) e.innerHTML=e.innerHTML.replace('Oyunu kapat','Menüye dön');
            });
            var box=document.getElementById('box');
            if(box && /kapatılsın mı/.test(box.innerHTML)){
              box.querySelectorAll('p').forEach(function(p){ p.innerHTML=p.innerHTML.replace('Oyun kapatılsın mı?','Oyunlar menüsüne dönülsün mü?'); });
              var y=document.getElementById('xYes'); if(y) y.textContent='Menüye dön';
            }
          }
          new MutationObserver(fix).observe(document.documentElement,{childList:true,subtree:true});
          fix();
        })();
        """
        cfg.userContentController.addUserScript(WKUserScript(source: js, injectionTime: .atDocumentEnd, forMainFrameOnly: true))
        web = WKWebView(frame: .zero, configuration: cfg)
        web.uiDelegate = self
        web.navigationDelegate = self
        web.isOpaque = false
        web.backgroundColor = bg
        web.scrollView.backgroundColor = bg
        web.scrollView.isScrollEnabled = false
        web.scrollView.bounces = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        view = web
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        openMenu()
    }

    private func openMenu() {
        if let url = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "www") {
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        } else {
            web.loadHTMLString("<html><body style='background:#141a2e;color:#fff;font:20px -apple-system;padding:40px'>Oyun dosyaları bulunamadı (www).</body></html>", baseURL: nil)
        }
    }

    func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
        if (message.body as? String) == "exit" {
            DispatchQueue.main.asyncAfter(deadline: .now() + 0.2) { self.openMenu() }
        }
    }

    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.reload()
    }

    override var prefersStatusBarHidden: Bool { true }
    override var prefersHomeIndicatorAutoHidden: Bool { true }
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask { .landscape }
}
