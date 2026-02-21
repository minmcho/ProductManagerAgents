import SwiftUI

struct ContentView: View {
    var body: some View {
        NavigationView {
            VStack(spacing: 20) {
                Image(systemName: "waveform.path.ecg")
                    .font(.system(size: 60))
                    .foregroundColor(.blue)
                
                Text("Product Manager Agent")
                    .font(.largeTitle)
                    .fontWeight(.bold)
                
                Text("Specialized platform for biomedical, genomics, clinical and health applications")
                    .font(.subheadline)
                    .multilineTextAlignment(.center)
                    .padding(.horizontal)
                
                VStack(spacing: 10) {
                    NavigationLink(destination: ProductsView()) {
                        FeatureCard(
                            title: "Products",
                            subtitle: "Manage biomedical products",
                            icon: "list.bullet.rectangle.portrait"
                        )
                    }
                    
                    NavigationLink(destination: ComplianceView()) {
                        FeatureCard(
                            title: "Compliance",
                            subtitle: "Monitor regulations",
                            icon: "checkmark.shield"
                        )
                    }
                    
                    NavigationLink(destination: DataAnalysisView()) {
                        FeatureCard(
                            title: "Data Analysis",
                            subtitle: "Analyze genomic data",
                            icon: "chart.bar.doc.horizontal"
                        )
                    }
                }
                .padding(.top, 20)
                
                Spacer()
            }
            .navigationTitle("Home")
        }
    }
}

struct FeatureCard: View {
    let title: String
    let subtitle: String
    let icon: String
    
    var body: some View {
        HStack {
            Image(systemName: icon)
                .font(.title2)
                .frame(width: 30)
            
            VStack(alignment: .leading) {
                Text(title)
                    .font(.headline)
                Text(subtitle)
                    .font(.caption)
                    .foregroundColor(.secondary)
            }
            
            Spacer()
            
            Image(systemName: "chevron.right")
                .foregroundColor(.secondary)
        }
        .padding()
        .background(Color(.systemGray6))
        .cornerRadius(10)
    }
}

struct ProductsView: View {
    var body: some View {
        Text("Products Management")
            .font(.title)
            .padding()
    }
}

struct ComplianceView: View {
    var body: some View {
        Text("Compliance Dashboard")
            .font(.title)
            .padding()
    }
}

struct DataAnalysisView: View {
    var body: some View {
        Text("Data Analysis Tools")
            .font(.title)
            .padding()
    }
}

struct ContentView_Previews: PreviewProvider {
    static var previews: some View {
        ContentView()
    }
}