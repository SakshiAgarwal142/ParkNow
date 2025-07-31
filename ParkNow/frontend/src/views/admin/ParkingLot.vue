<template>
  <MDBContainer class="mt-4">
    <!-- 🌟 Main Heading -->
    <MDBTypography tag="h2" class="text-center mb-4">Parking Lot Management</MDBTypography>

    <!-- 🔍 Search Bar -->
    <MDBInput label="Search Parking Location" v-model="searchQuery" @input="filterParkingLots" wrapperClass="mb-4" />

    <!-- ➕ Open Add Lot Modal Button -->
    <MDBBtn color="warning" @click="showAddForm = true" class="mb-3">
      ➕ Add Parking Lot
    </MDBBtn>


    <!-- ➕ Add Lot Modal -->
    <MDBModal v-model="showAddForm" staticBackdrop>
      <MDBModalHeader>
        <MDBTypography tag="h4" class="mb-0"> 🔍 New Parking Lot</MDBTypography>
      </MDBModalHeader>
      <MDBModalBody>
        <MDBForm @submit.prevent="addParkingLot">
          <MDBInput label="Prime Location Name" v-model="newLot.prime_location_name" required wrapperClass="mb-3" />
          <MDBInput label="Price per unit" type="number" v-model.number="newLot.price" required wrapperClass="mb-3" />
          <MDBInput label="Address" v-model="newLot.address" required wrapperClass="mb-3" />
          <MDBInput label="Pin Code" type="number" v-model="newLot.pin_code" required wrapperClass="mb-3" />
          <MDBInput label="Number of Spots" type="number" v-model.number="newLot.number_of_spots" required wrapperClass="mb-3" />
          <MDBCheckbox v-model="newLot.is_verified" label="Verified" wrapperClass="mb-3" />
        </MDBForm>
      </MDBModalBody>
      <MDBModalFooter>
        <MDBBtn color="secondary" @click="showAddForm = false">❌ Cancel</MDBBtn>
        <MDBBtn type="submit" color="success" @click="addParkingLot">💾 Save</MDBBtn>
      </MDBModalFooter>
    </MDBModal>

     <!-- ✏️ Edit Lot Modal -->
    <MDBModal v-model="showEditForm" staticBackdrop>
      <MDBModalHeader>
        <MDBTypography tag="h4" class="mb-0">Edit Parking Lot</MDBTypography>
      </MDBModalHeader>
      <MDBModalBody>
        <MDBForm @submit.prevent="saveLot">
          <MDBInput label="Prime Location Name" v-model="editLotData.prime_location_name" required wrapperClass="mb-3" />
          <MDBInput label="Price per unit" type="number" v-model.number="editLotData.price" required wrapperClass="mb-3" />
          <MDBInput label="Address" v-model="editLotData.address" required wrapperClass="mb-3" />
          <MDBInput label="Pin Code" type="number" v-model="editLotData.pin_code" required wrapperClass="mb-3" />
          <MDBInput label="Number of Spots" type="number" v-model.number="editLotData.number_of_spots" required wrapperClass="mb-3" />
          <MDBCheckbox v-model="editLotData.is_verified" label="Verified" wrapperClass="mb-3" />
        </MDBForm>
      </MDBModalBody>
      <MDBModalFooter>
        <MDBBtn color="secondary" @click="showEditForm = false">❌ Cancel</MDBBtn>
        <MDBBtn type="submit" color="success" @click="saveLot">💾 Save</MDBBtn>
      </MDBModalFooter>
    </MDBModal>


    <!-- 🗂️ Parking Lot Cards Wrapper -->
    <MDBRow>
      <MDBCol v-for="lot in filteredLots" :key="lot.id" md="6" lg="4" class="mb-4">
        <MDBCard class="keypad-card mb-4">
          <!-- 📌 Lot Header -->
          <MDBCardHeader class="d-flex justify-content-between align-items-center">
            <div>
              <MDBTypography tag="h5">{{ lot.prime_location_name }}</MDBTypography>
              <MDBBadge color="info" pill>Occupied: {{ lot.occupiedCount }}/{{ lot.totalCount }}</MDBBadge>
            </div>
            <div class="button-group d-flex gap-2 mt-2">
              <MDBBtn size="sm" @click="toggleView(lot.id)" color="info" class="me-2">{{ visibleLotId === lot.id ? 'Hide' : 'View' }}</MDBBtn>
              <MDBBtn size="sm" color="danger" @click="deleteLot(lot)">Delete</MDBBtn>
            </div>
          </MDBCardHeader>

          <!-- 🟦 Spots Grid -->
          <MDBCardBody>
            <div v-if="spotData[lot.id] && spotData[lot.id].length > 0" class="spots-grid">
              <div
                v-for="(spot, index) in spotData[lot.id]"
                :key="spot.id"
                class="spot-square"
                :class="{'available': spot.status === 'A', 'occupied': spot.status === 'O'}"
                @click="handleSpotClick(lot.id, index)"
              >
                {{ spot.status }}
              </div>
            </div>


            <!-- 👁️ Lot Details -->
            <MDBCollapse v-model="visibleLotId" :value="lot.id">
              <!-- 👁️ View Mode -->
              <MDBCardText v-if="editingLotId !== lot.id" class="mt-3">
                <p><strong>ID:</strong> {{ lot.id }}</p>
                <p><strong>Price per unit:</strong> ₹{{ lot.price }}</p>
                <p><strong>Address:</strong> {{ lot.address }}</p>
                <p><strong>PIN Code:</strong> {{ lot.pin_code }}</p>
                <p><strong>Spots:</strong> {{ lot.totalCount }}</p>
                <p><strong>Verified:</strong> {{ lot.is_verified ? 'Yes' : 'No' }}</p>
                <MDBBtn size="sm" color="warning" @click="startEditing(lot)" class="me-2">✏️ Update</MDBBtn>
              </MDBCardText>
            </MDBCollapse>
          </MDBCardBody>
        </MDBCard>
      </MDBCol>
    </MDBRow>

    <!-- ❗ No Lots Message -->
    <MDBAlert v-if="filteredLots.length === 0" color="warning" class="mt-3">
      No parking lots found.
    </MDBAlert>

    <!-- 🗑️ Delete Spot Modal -->
    <MDBModal v-model="showSpotDeleteModal" staticBackdrop>
      <MDBModalHeader>Parking Spot Details</MDBModalHeader>
      <MDBModalBody>
        <p><strong>Spot ID:</strong> {{ selectedSpot?.id }}</p>
        <p><strong>Status:</strong> {{ selectedSpot?.status === 'O' ? 'Occupied' : 'Available' }}</p>
        <p v-if="selectedSpot?.status === 'O'" class="text-danger">Cannot delete occupied spot.</p>
        <p v-else>Do you want to delete this <strong>Spot {{ selectedSpot?.number }}</strong>?</p>
      </MDBModalBody>
      <MDBModalFooter>
        <MDBBtn color="secondary" @click="showSpotDeleteModal = false">Close</MDBBtn>
        <MDBBtn color="danger" :disabled="selectedSpot?.status === 'O'" @click="confirmDeleteSpot">Delete</MDBBtn>
      </MDBModalFooter>
    </MDBModal>

    <!-- 📖 Reservation Details Modal -->
    <MDBModal v-model="showReservationModal">
      <MDBModalHeader>Reservation Info</MDBModalHeader>
      <MDBModalBody>
        <p><strong>Spot ID:</strong> {{ selectedReservation.spot_id }}</p>
        <p><strong>User ID:</strong> {{ selectedReservation.user_id }}</p>
        <p><strong>Vehicle Number:</strong> {{ selectedReservation.vehicle_number }}</p>
        <p><strong>Parking Time:</strong> {{ selectedReservation.parking_timestamp }}</p>
        <p><strong>Cost:</strong> ₹{{ selectedReservation.parking_cost || 'Pending' }}</p>
        <p><strong>Status:</strong> {{ selectedReservation.status }}</p>
      </MDBModalBody>
      <MDBModalFooter>
        <MDBBtn color="secondary" @click="showReservationModal = false">Close</MDBBtn>
      </MDBModalFooter>
    </MDBModal>
  </MDBContainer>
</template>


<script>
import axios from "axios";

export default {
  data() {
    return {
      // 🅿️ Parking Lots Data
      lots: [],

      // ➕ New Parking Lot Form Model
      newLot: {
        prime_location_name: "",
        price: null,
        address: "",
        pin_code: null,
        number_of_spots: null,
        is_verified: false,
      },

      // 📦 UI State
      showAddForm: false,           // Toggle for Add Lot form
      showEditForm: false,      // 🔥 For Edit Modal
      editLotData: {},          // 🔥 Pre-filled data for editing          // ID of the lot currently being edited
      filteredLots: [],             // Filtered list for search
      searchQuery: "",              // Search input value
      visibleLotId: null,           // Lot ID currently expanded/viewed
      spotData: {},                 // Spots data per lot

      // 🔘 Modal States
      spotModalVisible: false,      // Show spot modal
      selectedSpot: null,           // Spot selected for delete/view
      selectedReservation: null,    // Reservation details for occupied spot
      showSpotDeleteModal: false,   // Show delete spot confirmation modal
      showReservationModal: false,  // Show reservation details modal
    };
  },

  // 🚀 Fetch data on component mount
  mounted() {
    this.loadLots();
  },

  methods: {
    // 📥 Load all parking lots and their spots
    async loadLots() {
      try {
        const access_token = localStorage.getItem("access_token");
        const response = await axios.get("http://127.0.0.1:5000/api/parking_lot", {
          headers: { Authorization: `Bearer ${access_token}` },
        });
        this.lots = response.data;
        this.filteredLots = this.lots;

        // ⬇️ Fetch spots for each lot
        for (const lot of this.lots) {
          await this.fetchSpotsForLot(lot.id);
        }
      } catch (error) {
        console.error(error);
      }
    },

    // 🔍 Filter parking lots by search query
    filterParkingLots() {
      const query = this.searchQuery.toLowerCase();
      this.filteredLots = this.lots.filter((lot) =>
        lot.prime_location_name.toLowerCase().includes(query)
      );
    },

    // ✏️ Start editing a lot
    startEditing(lot) {
      const freshLot = this.lots.find(l => l.id === lot.id);
      this.editLotData = { ...freshLot };  // 🔁 Use latest data
      this.showEditForm = true;
    },


    // ❌ Cancel editing
    cancelEditing() {
      this.editLotData = {};
      this.showEditForm = false;
    },


    // 👁️ Toggle viewing details of a parking lot
    toggleView(lotId) {
      if (this.visibleLotId === lotId) {
        this.visibleLotId = null;
      } else {
        this.visibleLotId = lotId;
        if (!this.spotData[lotId]) {
          this.fetchSpotsForLot(lotId); // fetch only if not already fetched
        }
      }
    },

    // ➕ Add a new parking lot
    async addParkingLot() {
      try {
        const access_token = localStorage.getItem("access_token");
        const response = await axios.post(
          "http://127.0.0.1:5000/api/parking_lot",
          { ...this.newLot },
          { headers: { Authorization: `Bearer ${access_token}` } }
        );

        console.log(response.data);

        // Reset form & refresh lots
        this.newLot = {
          prime_location_name: "",
          price: null,
          address: "",
          pin_code: null,
          number_of_spots: null,
          is_verified: false,
        };
        this.showAddForm = false;
        this.loadLots();
      } catch (error) {
        console.log(error);
      }
    },

    // 🗑️ Delete a parking lot
    async deleteLot(lot) {
      try {
        const access_token = localStorage.getItem("access_token");
        const response = await axios.delete("http://127.0.0.1:5000/api/parking_lot", {
          headers: { Authorization: `Bearer ${access_token}` },
          data: { id: lot.id },
        });
        console.log(response.data);
        this.loadLots();
      } catch (error) {
        console.error("Error deleting lot:", error.response?.data || error.message);
      }
    },

    // 💾 Save updates to a parking lot
  async saveLot() {
    try {
      const access_token = localStorage.getItem("access_token");
      const response = await axios.put(
        "http://127.0.0.1:5000/api/parking_lot",
        { ...this.editLotData },
        { headers: { Authorization: `Bearer ${access_token}` } }
      );
      console.log(response.data);

      this.showEditForm = false; // close modal
      await this.loadLots();          // Refresh all lots
      await this.fetchSpotsForLot(this.editLotData.id);  // Get fresh spot count too

    } catch (error) {
      console.error("Error saving lot:", error.response?.data || error.message);
    }
  },


    // 🔢 Get occupied spot count for a lot
    // getOccupiedCount(lotId) {
    //   return this.spotData[lotId]?.filter(s => s.status === 'occupied').length || 0;
    // },

    // 📥 Fetch all spots for a given lot
      async fetchSpotsForLot(lotId) {
        try {
          const access_token = localStorage.getItem("access_token");
          const response = await axios.get(
            `http://127.0.0.1:5000/api/parking_spot/${lotId}`,
            { headers: { Authorization: `Bearer ${access_token}` } }
          );
          const spots = response.data;

          this.spotData = { ...this.spotData, [lotId]: spots };

          // Update the lot in this.lots
          this.lots = this.lots.map(lot => {
            if (lot.id === lotId) {
              return {
                ...lot,
                totalCount: spots.length,
                number_of_spots: spots.length,
                occupiedCount: spots.filter(s => s.status === 'O').length,
              };
            }
            return lot;
          });

          // ✅ Update filteredLots too so it's reactive in UI
          this.filteredLots = this.filteredLots.map(lot => {
            if (lot.id === lotId) {
              return {
                ...lot,
                totalCount: spots.length,
                number_of_spots: spots.length,
                occupiedCount: spots.filter(s => s.status === 'O').length,
              };
            }
            return lot;
          });

        } catch (error) {
          console.error(`Error fetching spots for lot ${lotId}:`, error);
        }
      },

    // 🖱️ Handle spot click (delete or view reservation)
    handleSpotClick(lotId, spotIndex) {
      const spot = this.spotData[lotId][spotIndex];
      if (!spot) return;

      if (spot.status === 'A') {
        this.selectedSpot = { ...spot, lotId };
        this.showSpotDeleteModal = true;
      } else if (spot.status === 'O') {
        this.fetchReservationDetails(spot.id);
      }
    },


    // 📖 Fetch reservation details for an occupied spot
    async fetchReservationDetails(spotId) {
      try {
        const access_token = localStorage.getItem("access_token");
        const response = await axios.get(
          `http://127.0.0.1:5000/api/reservation/spot/${spotId}`,
          { headers: { Authorization: `Bearer ${access_token}` } }
        );
        this.selectedReservation = response.data;
        this.showReservationModal = true;
      } catch (error) {
        console.error("Failed to fetch reservation", error);
      }
    },
    
    // 🗑️ Confirm deletion of a parking spot
    async confirmDeleteSpot() {
      if (!this.selectedSpot || this.selectedSpot.status === 'O') {
        this.$toast?.error?.("Cannot delete occupied spot.");
        return;
      }

      try {
        const access_token = localStorage.getItem("access_token");
        const response = await fetch(
          `http://localhost:5000/api/parking_spot/${this.selectedSpot.id}`,
          {
            method: 'DELETE',
            headers: { Authorization: `Bearer ${access_token}` },
          }
        );
        const data = await response.json();

        if (response.ok) {
          this.$toast?.success?.("Spot deleted successfully");
          this.showSpotDeleteModal = false;



          await this.fetchSpotsForLot(this.selectedSpot.lotId);
        } else {
          this.$toast?.error?.(data?.error || "Failed to delete spot");
        }
      } catch (error) {
        console.error("Delete failed", error);
        this.$toast?.error?.("Error deleting spot");
      }
    },
  }
};
</script>


<style scoped>
@import "@/assets/admin/parking_lot";
</style>
