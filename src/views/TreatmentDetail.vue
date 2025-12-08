<template>
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
    <!-- Main Treatment Card -->
    <div class="bg-white rounded-3xl shadow-xl overflow-hidden border border-gray-100">
      
      <!-- Hero Header with Gradient -->
      <div class="bg-gradient-to-r from-blue-600 to-indigo-700 p-10 text-white relative overflow-hidden">
        <div class="absolute top-0 right-0 -mt-10 -mr-10 opacity-10">
          <svg class="w-64 h-64" fill="currentColor" viewBox="0 0 20 20"><path fill-rule="evenodd" d="M10 2a1 1 0 011 1v1.323l3.954 1.582 1.699-3.181a1 1 0 111.772.954L17.387 9H19a1 1 0 110 2h-1.613l1.036 5.322a1 1 0 11-1.964.376L15.377 11H8.623l-1.082 5.698a1 1 0 11-1.964-.376L6.613 11H5a1 1 0 110-2h1.613l-1.036-5.322a1 1 0 111.772-.954l1.699 3.181L13 4.323V3a1 1 0 011-1h-4a1 1 0 010 0z" clip-rule="evenodd"></path></svg>
        </div>
        <div class="relative z-10">
          <div class="inline-flex items-center bg-white/20 backdrop-blur-sm px-4 py-1.5 rounded-full text-sm font-medium mb-4">
             <span class="mr-2">✨</span> AI Recommended Treatment
          </div>
          <h1 class="text-5xl font-extrabold tracking-tight mb-2">{{ departmentName }}</h1>
          <p class="text-blue-100 text-xl max-w-2xl">World-class specialized care tailored to your specific condition.</p>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-0">
        <!-- Left Content: Medical Details -->
        <div class="lg:col-span-2 p-10 space-y-8">
            
            <!-- AI Identification Badge -->
            <div v-if="reason" class="bg-indigo-50 border-l-4 border-indigo-600 p-6 rounded-r-xl">
                <h3 class="text-sm font-bold text-gray-500 uppercase tracking-wider mb-1">We Identified</h3>
                <p class="text-2xl font-bold text-indigo-900">{{ reason }}</p>
            </div>

            <!-- Condition Description -->
            <div class="prose prose-lg text-gray-600">
                <h3 class="text-2xl font-bold text-gray-800 mb-4">Understanding Your Condition</h3>
                <p class="leading-relaxed">
                   {{ description }}
                </p>
                
                <div class="mt-6 grid grid-cols-1 md:grid-cols-2 gap-4">
                     <div class="bg-gray-50 p-4 rounded-lg">
                        <span class="block text-sm text-gray-400 font-semibold uppercase">Typical Symptoms</span>
                        <span class="font-medium text-gray-800">Lower back pain, Leg numbness, Difficulty walking</span>
                     </div>
                     <div class="bg-gray-50 p-4 rounded-lg">
                        <span class="block text-sm text-gray-400 font-semibold uppercase">Recovery Time</span>
                        <span class="font-medium text-gray-800">Varies (2-6 Weeks for non-surgical)</span>
                     </div>
                </div>
            </div>

             <!-- Stats -->
             <div class="flex items-center space-x-8 pt-6 border-t border-gray-100">
                <div>
                    <div class="flex items-center text-yellow-500 mb-1">
                        <svg class="w-6 h-6 fill-current" viewBox="0 0 20 20"><path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z"></path></svg>
                        <span class="text-2xl font-bold text-gray-900 ml-2">94%</span>
                    </div>
                    <p class="text-sm text-gray-500">Patient Satisfaction</p>
                </div>
                <div class="h-10 w-px bg-gray-200"></div>
                <div>
                     <p class="text-2xl font-bold text-indigo-600 mb-1">$7,500+</p>
                     <p class="text-sm text-gray-500">Starting Price</p>
                </div>
             </div>
        </div>

        <!-- Right Content: Chat Bot -->
        <div class="lg:col-span-1 bg-gray-50 border-l border-gray-200 p-0 flex flex-col h-full min-h-[600px]">
            <div class="p-6 border-b border-gray-200 bg-white">
                <div class="flex items-center justify-between">
                    <div class="flex items-center">
                        <div class="w-10 h-10 rounded-full bg-indigo-100 flex items-center justify-center mr-3">
                             <span class="text-xl">🤖</span>
                        </div>
                        <div>
                            <h3 class="font-bold text-gray-900">Package Advisor</h3>
                            <p class="text-xs text-green-600 flex items-center">
                                <span class="w-2 h-2 bg-green-500 rounded-full mr-1.5"></span>
                                Online
                            </p>
                        </div>
                    </div>
                </div>
                
                <!-- Documents Required Button -->
                <button 
                    @click="showDocsModal = true"
                    class="mt-4 w-full bg-indigo-50 hover:bg-indigo-100 text-indigo-700 font-semibold py-2 px-4 rounded-lg flex items-center justify-center transition-colors text-sm border border-indigo-200"
                >
                    <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                    <span>Documents Required</span>
                </button>
            </div>
            
            <!-- Embedded Chat Component -->
            <div class="flex-1 overflow-hidden">
                <EmbeddedChat :department="departmentName" />
            </div>
        </div>

      </div>
    </div>

    <!-- Documents Modal -->
    <div v-if="showDocsModal" class="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm animate-fade-in">
        <div class="bg-white rounded-2xl shadow-2xl max-w-2xl w-full max-h-[85vh] flex flex-col overflow-hidden">
            <!-- Modal Header -->
            <div class="bg-indigo-600 p-6 flex justify-between items-center text-white shrink-0">
                <h3 class="text-xl font-bold flex items-center">
                    <svg class="w-6 h-6 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                    Required Documents Checklist
                </h3>
                <button @click="showDocsModal = false" class="text-white/80 hover:text-white transition-colors">
                    <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
                </button>
            </div>
            
            <!-- Modal Body (Scrollable) -->
            <div class="p-8 overflow-y-auto custom-scrollbar">
                
                <div class="mb-8">
                    <h4 class="text-lg font-bold text-indigo-900 mb-4 border-b border-indigo-100 pb-2">1. Medical Documents Required From the Patient</h4>
                    <ul class="space-y-4">
                        <li class="bg-gray-50 p-4 rounded-lg">
                            <strong class="block text-gray-800 mb-2">A. Core Medical Records</strong>
                            <ul class="list-disc list-inside text-sm text-gray-600 space-y-1 ml-2">
                                <li>Complete medical history</li>
                                <li>Current diagnosis report (orthopedic condition)</li>
                                <li>Consultation notes from the treating orthopedic specialist in the U.S.</li>
                                <li>X-rays, CT scans, MRI scans</li>
                                <li>Blood test results / lab reports</li>
                                <li>Electrocardiogram (ECG/EKG) if required for surgery clearance</li>
                                <li>Past surgical records (if any)</li>
                                <li>List of current medications</li>
                                <li>Allergy history</li>
                                <li>Physical therapy reports (if previously done)</li>
                            </ul>
                        </li>
                        <li class="bg-gray-50 p-4 rounded-lg">
                            <strong class="block text-gray-800 mb-2">B. Preoperative Clearance Documents</strong>
                            <ul class="list-disc list-inside text-sm text-gray-600 space-y-1 ml-2">
                                <li>Medical fitness certificate from a U.S. physician</li>
                                <li>Anesthesia clearance evaluation (if required)</li>
                                <li>Vaccination records</li>
                            </ul>
                        </li>
                         <li class="bg-gray-50 p-4 rounded-lg">
                            <strong class="block text-gray-800 mb-2">C. Additional Medical Authorizations</strong>
                            <ul class="list-disc list-inside text-sm text-gray-600 space-y-1 ml-2">
                                <li>Referral letter (optional but helpful)</li>
                                <li>Letter from primary care physician summarizing overall health</li>
                            </ul>
                        </li>
                    </ul>
                </div>

                <div class="mb-8">
                    <h4 class="text-lg font-bold text-indigo-900 mb-4 border-b border-indigo-100 pb-2">2. Documents Required From U.S. Hospitals / Providers</h4>
                    <div class="grid md:grid-cols-2 gap-4">
                        <div class="bg-gray-50 p-4 rounded-lg">
                             <strong class="block text-gray-800 mb-2">A. From treating doctor/clinic</strong>
                             <ul class="list-disc list-inside text-sm text-gray-600 space-y-1">
                                <li>Diagnostic summary letter</li>
                                <li>Treatment history</li>
                                <li>Reason for seeking surgery abroad</li>
                                <li>Copies of medical imaging signed by a radiologist</li>
                             </ul>
                        </div>
                        <div class="bg-gray-50 p-4 rounded-lg">
                             <strong class="block text-gray-800 mb-2">B. From U.S. hospitals</strong>
                             <ul class="list-disc list-inside text-sm text-gray-600 space-y-1">
                                <li>Release of medical records (HIPAA form signed)</li>
                                <li>Hospitalization records (if patient was admitted previously)</li>
                             </ul>
                        </div>
                    </div>
                </div>

                <div class="mb-8">
                    <h4 class="text-lg font-bold text-indigo-900 mb-4 border-b border-indigo-100 pb-2">3. Insurance-Related Documents</h4>
                    <ul class="space-y-3 p-4 bg-gray-50 rounded-lg">
                         <li class="flex items-start">
                            <span class="text-indigo-500 mr-2 mt-0.5">▪</span>
                            <span class="text-sm text-gray-600"><strong>From Provider:</strong> Insurance policy, Summary of benefits (SOB), Pre-authorization letter, Denial letter (if applicable), Travel medical insurance policy.</span>
                         </li>
                         <li class="flex items-start">
                            <span class="text-indigo-500 mr-2 mt-0.5">▪</span>
                            <span class="text-sm text-gray-600"><strong>Billing:</strong> Recent medical bills, Proof of payment / claim history.</span>
                         </li>
                    </ul>
                </div>

                 <div class="mb-8">
                    <h4 class="text-lg font-bold text-indigo-900 mb-4 border-b border-indigo-100 pb-2">4. Travel & Legal Documents</h4>
                    <div class="bg-blue-50 border border-blue-100 p-4 rounded-lg">
                        <ul class="list-disc list-inside text-sm text-gray-700 space-y-2">
                            <li><strong>Identification:</strong> Valid U.S. passport (6+ months validity), Medical Visa (e.g., India, Thailand).</li>
                            <li><strong>Supporting Docs:</strong> Proof of U.S. address, Social Security card (optional), Form I-94 (non-citizens).</li>
                        </ul>
                    </div>
                </div>

                <div class="grid md:grid-cols-2 gap-6 mb-8">
                    <div>
                        <h4 class="text-lg font-bold text-indigo-900 mb-3 border-b border-indigo-100 pb-2">5. Financial & Payment</h4>
                         <ul class="list-disc list-inside text-sm text-gray-600 space-y-1 bg-gray-50 p-4 rounded-lg h-full">
                            <li>Bank statements (last 3–6 months)</li>
                            <li>Proof of funds for treatment & stay</li>
                            <li>Credit card authorization forms</li>
                            <li>Cost estimate letter (pre-travel)</li>
                            <li>Payment receipts / deposit confirmations</li>
                         </ul>
                    </div>
                    <div>
                        <h4 class="text-lg font-bold text-indigo-900 mb-3 border-b border-indigo-100 pb-2">6. Travel Logistics</h4>
                         <ul class="list-disc list-inside text-sm text-gray-600 space-y-1 bg-gray-50 p-4 rounded-lg h-full">
                            <li>Flight itinerary or booking confirmation</li>
                            <li>Hotel or accommodation reservation</li>
                            <li>Medical attendant documents</li>
                            <li>Emergency contact details</li>
                         </ul>
                    </div>
                </div>

                 <div class="mb-8">
                    <h4 class="text-lg font-bold text-red-700 mb-4 border-b border-red-100 pb-2">7. Required by Destination Hospital (Critical)</h4>
                    <div class="bg-red-50 border border-red-100 p-4 rounded-lg">
                         <ul class="grid grid-cols-2 gap-2 text-sm text-gray-700">
                             <li class="flex items-center"><svg class="w-4 h-4 text-red-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg> Patient registration form</li>
                             <li class="flex items-center"><svg class="w-4 h-4 text-red-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg> Passport copy & Visa copy</li>
                             <li class="flex items-center"><svg class="w-4 h-4 text-red-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg> Surgery consent form</li>
                             <li class="flex items-center"><svg class="w-4 h-4 text-red-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg> Advance payment confirmation</li>
                             <li class="flex items-center col-span-2"><svg class="w-4 h-4 text-red-500 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg> International patient consent forms</li>
                         </ul>
                    </div>
                </div>
                
                 <div>
                    <h4 class="text-lg font-bold text-gray-600 mb-2">Optional Helpful Documents</h4>
                    <p class="text-sm text-gray-500 italic">Doctor-to-doctor communication letter, Fit-to-fly certificate, Disability assistance request.</p>
                </div>

            </div>
            
            <!-- Footer -->
            <div class="bg-gray-50 px-6 py-4 border-t border-gray-200 flex justify-end shrink-0">
                <button 
                    @click="showDocsModal = false"
                    class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-2 px-6 rounded-xl transition-colors"
                >
                    Close Checklist
                </button>
            </div>
        </div>
    </div>
  </div>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
import EmbeddedChat from '../components/EmbeddedChat.vue'

const showDocsModal = ref(false)

const route = useRoute()
const departmentName = computed(() => route.params.name || 'Orthopedics')
const reason = computed(() => route.query.reason || 'Disc herniation at L4–L5')

// Dynamic description based on the provided text for L4-L5
const description = computed(() => {
    if (reason.value.includes('L4') || reason.value.includes('L5') || reason.value.includes('Disc')) {
        return "A disc herniation at L4–L5 occurs when the disc between the fourth and fifth lumbar vertebrae slips or protrudes outward. This often compresses the sciatic nerve, leading to symptoms like sharp lower-back pain, leg pain, tingling, or weakness. Our Orthopedics specialists have a proven ★94% satisfaction rate, offering effective options such as physiotherapy, minimally invasive spine procedures, and advanced surgical techniques."
    }
    return "Our specialized department offers world-class care for this condition, using the latest medical advancements to ensure a quick and effective recovery."
})
</script>
