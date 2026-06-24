// Command server is the polyrepo-lab Go API service.
// For now it serves two tiny HTTP endpoints. Later it will speak the shared
// proto contract that the Rust CLI and Python tool also use.
package main

import (
	"fmt"
	"log"
	"net/http"

	"github.com/kondrat/polyrepo-lab/services/go-api/greeter"
)

func main() {
	http.HandleFunc("/greet", func(w http.ResponseWriter, r *http.Request) {
		name := r.URL.Query().Get("name")
		if name == "" {
			name = "world"
		}
		fmt.Fprintln(w, greeter.Greet(name))
	})
	http.HandleFunc("/healthz", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "ok")
	})

	addr := ":8080"
	log.Printf("go-api listening on %s", addr)
	log.Fatal(http.ListenAndServe(addr, nil))
}
